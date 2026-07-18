import sqlite3
from config import DATABASE


def get_database_schema() -> str:
    """
    Reads the SQLite database schema and returns it
    in a format suitable for prompting the LLM.
    """

    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()

    # Get all user tables
    cursor.execute("""
        SELECT name
        FROM sqlite_master
        WHERE type='table'
        AND name NOT LIKE 'sqlite_%';
    """)

    tables = cursor.fetchall()

    schema = ""

    for (table_name,) in tables:

        schema += f"Table: {table_name}\n"

        cursor.execute(f"PRAGMA table_info({table_name});")

        columns = cursor.fetchall()

        for column in columns:
            column_name = column[1]
            column_type = column[2]

            schema += f"- {column_name} ({column_type})\n"

        schema += "\n"

    conn.close()

    return schema