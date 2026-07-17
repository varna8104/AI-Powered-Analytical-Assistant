import os
import sqlite3
import pandas as pd
from dotenv import load_dotenv
from groq import Groq

# 1. Configuration
load_dotenv(dotenv_path='.env.local')
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def get_schema_context():
    """Dynamically fetches table and column names for the LLM."""
    conn = sqlite3.connect('beverages.db')
    cursor = conn.cursor()
    cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
    tables = cursor.fetchall()
    
    schema_info = "Database Schema:\n"
    for table in tables:
        table_name = table[0]
        cursor.execute(f"PRAGMA table_info({table_name});")
        columns = [row[1] for row in cursor.fetchall()]
        schema_info += f"- Table '{table_name}' has columns: {', '.join(columns)}\n"
    
    conn.close()
    return schema_info

def llm_api_call(prompt, system_instruction):
    """Sends prompt to Groq using the latest stable model."""
    chat_completion = client.chat.completions.create(
        messages=[
            {"role": "system", "content": system_instruction},
            {"role": "user", "content": prompt}
        ],
        model="llama-3.3-70b-versatile",
    )
    return chat_completion.choices[0].message.content

def run_assistant(question):
    schema = get_schema_context()
    
    # 2. SYSTEM 1: SQL Generation (Strict & Grounded)
    system_sql = (
        f"You are a SQL expert. Schema:\n{schema}\n"
        "Return ONLY the raw SQL query. Do NOT use markdown code blocks or backticks. "
        "Do NOT include any explanations or introductory text. "
        "For aggregation questions, use correct column names like Product_Category and Net_Revenue_USD."
    )
    
    sql_query = llm_api_call(f"Write SQL for: {question}", system_sql)
    sql_query = sql_query.replace("```sql", "").replace("```", "").strip()
    print(f"DEBUG: Executing SQL: {sql_query}")

    # 3. Execution
    conn = sqlite3.connect('beverages.db')
    try:
        df = pd.read_sql_query(sql_query, conn)
        
        # 4. SYSTEM 2: Senior Business Analyst (Data-Driven)
        system_summary = (
            "You are a Senior Business Analyst. Analyze the provided result data carefully. "
            "Use ALL rows in the result to form your answer. "
            "If the data is a single result, interpret it directly as the answer. "
            "Be confident, direct, and do not claim data is missing if it is present."
        )
        
        summary = llm_api_call(f"Question: {question}. Data: {df.to_string()}", system_summary)
        return summary, df
    except Exception as e:
        return f"Query Error: {e}", None
    finally:
        conn.close()

if __name__ == "__main__":
    print("Beverages AI Assistant Initialized.")
    while True:
        user_input = input("\nAsk a question: ")
        if user_input.lower() == 'exit': break
        
        summary, data = run_assistant(user_input)
        print(f"\nAI Summary: {summary}")
        if data is not None: print(f"\nData:\n{data}")