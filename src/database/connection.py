import sqlite3
from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parents[2]
DB_PATH = BASE_DIR / "data" / "processed" / "fmcg.db"


def execute_query(query):
    """
    Execute SQL query and return a DataFrame.
    """
    conn = sqlite3.connect(DB_PATH)

    df = pd.read_sql_query(query, conn)

    conn.close()

    return df


if __name__ == "__main__":

    query = """
   SELECT
    Category,
    AVG("Margin_%") AS Avg_Margin
FROM sales
GROUP BY Category;
    """

    result = execute_query(query)

    print(result)