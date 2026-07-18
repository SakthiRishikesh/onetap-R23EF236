from src.llm.client import client
from config import MODEL_NAME


def generate_response(question: str, dataframe):

    prompt = f"""
You are an expert FMCG Business Analyst.

The user asked:
{question}

The SQL query returned the following data:

{dataframe.to_string(index=False)}

Your job is to:
1. Explain the results in simple English.
2. Mention the most important insight.
3. Keep the response concise (3-6 sentences).
4. If the table is empty, tell the user no matching records were found.
"""

    response = client.chat.completions.create(
        model=MODEL_NAME,
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0.3
    )

    summary = response.choices[0].message.content.strip()

    return summary