from src.llm.client import client
from src.llm.prompts import SQL_GENERATION_PROMPT
from src.database.schema import get_database_schema
from config import MODEL_NAME


def generate_sql(question: str) -> str:

    schema = get_database_schema()

    prompt = SQL_GENERATION_PROMPT.format(
        schema=schema,
        question=question
    )

    response = client.chat.completions.create(
        model=MODEL_NAME,
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0
    )

    sql = response.choices[0].message.content.strip()

    sql = sql.replace("```sql", "")
    sql = sql.replace("```", "")
    sql = sql.strip()

    return sql