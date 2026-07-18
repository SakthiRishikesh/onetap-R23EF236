import sqlite3
from pathlib import Path

# Project Root
BASE_DIR = Path(__file__).resolve().parents[2]

DB_PATH = BASE_DIR / "data" / "processed" / "fmcg.db"


def create_database():
    conn = sqlite3.connect(DB_PATH)

    print("Database created successfully!")

    conn.close()


if __name__ == "__main__":
    create_database()