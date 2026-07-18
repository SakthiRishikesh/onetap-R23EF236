import sqlite3
import pandas as pd

DB_PATH = "data/processed/fmcg.db"


def execute_query(sql):
    conn = sqlite3.connect(DB_PATH)

    df = pd.read_sql_query(sql, conn)

    conn.close()

    return df