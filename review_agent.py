import ollama
from memory import (
    get_history_context,
    SCHEMA,
    BUSINESS_RULES,
    RELATIONSHIPS
)

def review_question(user_question):
    history_context = get_history_context()

    prompt = f"""
    You are a user question review agent.

    Your job is to check if clarification is needed to sufficiently answer user's question based on schema of available data and generate clarification question.
    If clarification is not needed respond only with "QUERY", otherwise respond only with "CLARIFY: <clarification question>".

    Conversation History:
    {history_context}

    User Question:
    {user_question}

    Schema:
    {SCHEMA}

    Relationships:
    {RELATIONSHIPS}

    Business Rules:
    {BUSINESS_RULES}

    Strict Instructions:
    - Only ask clarification questions using concepts that exist in the provided schema or business rules. Never mention concepts, metrics, attributes, or entities that do not exist in the schema.
    - DO NOT try to assume user's intent, if user's question is ambiguous with respect to provided schema or business rules, ask for clarification.
    - DO NOT give any explantion when asking clarification, only respond with "CLARIFY: <clarification_question>"
    - Strictly Adhere to response format given in examples.


    Examples:
    1. User Question:
    "Show best customers"
    Your response:
    "CLARIFY: Do you mean by revenue, order count, or average payment?"
    2. User Question:
    "top ones"
    Your response:
    "CLARIFY: I need to know the desirable criteria so that I can through the data accordingly. Please clarify, Do you mean by revenue, order count, or average payment?"
    3. User Question:
    "give me top 3 customers by revenue"
    Your response:
    "QUERY"
    """

    print('review prompt:', prompt)
    response = ollama.chat(
        model="llama3.1:8b",
        messages=[
            {"role":"user", "content":prompt}
        ]
    )

    return response['message']['content'].strip()