import ollama
from memory import (
    get_history_context,
    SCHEMA,
    BUSINESS_RULES,
    RELATIONSHIPS
)
def generate_query(user_question):
    history_context = get_history_context()

    prompt = f"""
    You are an expert SQLite business analyst. Your task is to generate accurate SQL.

    Conversation History:
    {history_context}

    Current User Question:
    {user_question}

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
        model = "llama3.1:8b",
        messages=[{"role":"user", "content":prompt}]
    )
    sql = response["message"]["content"].strip()
    sql = sql.replace("```sql","").replace("```","").strip()
    return sql