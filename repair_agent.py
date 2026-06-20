import ollama
from memory import (
    get_history_context,
    SCHEMA,
    BUSINESS_RULES,
    RELATIONSHIPS
)
def fix_query(user_question, failed_sql, error_msg):
    history_context = get_history_context()
    
    prompt = f"""
    You are an expert SQLite SQL generator.
    A previous SQL query failed.

    Your task: Correct the SQL based on database error. Return new SQL with corrections that still answers the user question correctly.

    Conversation History:
    {history_context}

    Current User Question:
    {user_question}

    Failed SQL:
    {failed_sql}

    Database error:
    {error_msg}

    Schema:
    {SCHEMA}

    Relationships:
    {RELATIONSHIPS}

    Business Rules:
    {BUSINESS_RULES}

    Instructions:
    - Return ONLY executable SQLite SQL
    - Return EXACTLY one SQL query
    - No markdown
    - No explanations
    - Use only provided schema
    - Follow relationships exactly
    - Follow business rules exactly
    - If current question references previous conversation, use conversation history to infer intent
    """
    response = ollama.chat(
        model='llama3.1:8b',
        messages=[
            {'role':'system','content':'You fix broken SQLite SQL queries.'},
            {'role':'user', 'content':prompt}
        ]
    )
    sql = response['message']['content'].strip()
    sql = sql.replace("```sql", '').replace("```",'').strip()

    return sql