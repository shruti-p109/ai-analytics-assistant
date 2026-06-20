# UI only
import streamlit as st
from db_utils import run_query
from query_agent import generate_query
from insight_agent import explain_results
from repair_agent import fix_query
from review_agent import review_question

# intializations
MAX_CLARIFICATIONS = 2

if "messages" not in st.session_state:
    st.session_state.messages = []

if "pending_clarification" not in st.session_state:
    st.session_state.pending_clarification = None

st.title("BizLens AI")
st.caption("Natural language business intelligence over e-commerce data")
st.markdown("""
### Example Questions
- Top 5 payment types by total revenue
- Which order statuses have the highest counts?
- Top 10 customers by spend
- Average freight cost by seller
""")

# Render existing conversation
# st.chat_message: Creates a container designed specifically for chat logs.
# message['role']: Dynamically assigns who sent the message (typically 'user' or 'assistant'). Streamlit automatically changes the avatar icon, background color, and alignment based on this string.
# with block: A context manager that tells Streamlit, "Put everything indented below this line inside this specific chat bubble."
for message in st.session_state.messages:
    with st.chat_message(message['role']):
        if "content" in message:
            st.write(message['content'])
        if "sql" in message:
            st.code(message['sql'], language="sql")
        if "data" in message:
            st.dataframe(message['data'])

question = st.chat_input("Ask a business question...")
if question:
        # save to chat UI
        st.session_state.messages.append(
            {
                "role": "user",
                "content": question
            }
        )
        with st.chat_message('user'):
            st.write(question)
            print('user question:', question)
        with st.chat_message('assistant'):
            try:
                # check if pending clarification
                if pending := st.session_state.pending_clarification:
                    question_for_review = f"""
                    Original user Question:
                    {pending['original_question']}

                    User clarification:
                    {question}
                    """
                else: # no pending clarification - treat as if separate question
                    question_for_review = question
                # call review agent with question to review
                decision = review_question(question_for_review)
                print('review decision', decision)
                if decision.startswith('CLARIFY:'):
                    # if first clarification
                    clarification = decision.replace('CLARIFY: ', '')
                    if pending is None:
                        print('first clarification')
                        st.session_state.pending_clarification = {
                            'original_question': question,
                            'clarification_count': 1
                        }
                        assistant_msg = clarification
                    else: # additional clarification
                        print('max xlarifications reached')
                        if (st.session_state.pending_clarification['clarification_count']) >= MAX_CLARIFICATIONS:
                            assistant_msg = "Sorry, I still don't understand the request. Please ask a more specific question."
                            st.session_state.pending_clarification = None
                        else:
                            st.session_state.pending_clarification['clarification_count'] += 1
                            assistant_msg = clarification
                    # save assistant clarification
                    # TO DO: dont save it in chat ui message, store it separately in clarification history
                    st.session_state.messages.append({
                        "role": "assistant",
                        "content": assistant_msg
                    })
                    # display clarification
                    st.write(assistant_msg)
                    st.stop()

                # clarification resolved or separate question which needs no clarification - either way, go ahead with SQL generation
                # determine final_question to pass on for query generation
                if pending := st.session_state.pending_clarification: # if this was response to clarification question
                    final_question = f"""
                    Original user question:
                    {pending['original_question']}

                    User clarification:
                    {question}
                    """
                else:
                    final_question = question
                print('final_question', final_question)
                # clear the clarification state
                st.session_state.pending_clarification = None
                
                # generate sql
                sql = generate_query(question)
                st.subheader("Generated SQL:")
                st.code(sql, language="sql")

                # run sql
                result, error = run_query(sql)
                if error:
                    st.warning('Initial query failed. Attempting automatic correction...')
                    # retry once
                    corrected_sql = fix_query(question, sql, error)
                    st.subheader('Corrected SQL:')
                    st.code(corrected_sql, language="sql")

                    result, error = run_query(corrected_sql)

                # if retry fails, show error
                if error:
                    st.error("Query execution failed. Please try rephrasing your question")
                    st.code(error, language=sql)
                else:
                    st.subheader("Results:")
                    st.dataframe(result)

                    if len(result.columns) == 2:
                        numeric_cols = result.select_dtypes(include=['number']).columns

                        if len(numeric_cols) == 1:
                            if result[result.columns[0]].nunique() <= 20:
                                st.subheader("Visualization:")
                                st.bar_chart(result.set_index(result.columns[0]))

                    explanation = explain_results(question, result)
                    st.subheader("Business Summary:")
                    st.write(explanation)

                    # update memory with assistant's response
                    assistant_message = {
                        'role': 'assistant',
                        'content': explanation,
                        'sql': sql,
                        'data': result
                    }
                    st.session_state.messages.append(
                        assistant_message
                    )
            except Exception as e:
                st.error(str(e))