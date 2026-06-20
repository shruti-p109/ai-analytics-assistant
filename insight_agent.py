import ollama

def explain_results(user_query, results_df):
    prompt = f"""
    You are business data analyst.

    Your task:
    Interpret query results and provide business insight summary.

    User question:
    {user_query}

    Query results:
    {results_df}

    STRICT RULES:
    - DO NOT ask follow up question
    - OUPUT only the analysis
    - Keep response under 4 sentences
    - Be precise and factual
    """
    response = ollama.chat(model='llama3.1:8b', messages=[{'role':'user','content':prompt}])
    return response['message']['content']