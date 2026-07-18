import pandas as pd
import sqlite3
from pathlib import Path

# Project paths
BASE_DIR = Path(__file__).resolve().parents[2]

DATA_PATH = BASE_DIR / "data" / "raw" / "sales_data.csv"
OUTPUT_PATH = BASE_DIR / "data" / "processed" / "cleaned_sales.csv"
DB_PATH = BASE_DIR / "data" / "processed" / "fmcg.db"


def clean_data(df):
    """Clean the dataset."""

    # Remove duplicate rows
    df = df.drop_duplicates()

    # Convert Invoice_Date to datetime
    df["Invoice_Date"] = pd.to_datetime(df["Invoice_Date"])

    # Clean column names
    df.columns = (
        df.columns
        .str.strip()
        .str.replace(" ", "_", regex=False)
        .str.replace("%", "Percentage", regex=False)
        .str.replace("/", "_", regex=False)
    )

    return df


def save_cleaned_data(df):
    """Save cleaned data to CSV."""
    df.to_csv(OUTPUT_PATH, index=False)
    print("Cleaned dataset saved.")


if __name__ == "__main__":

    # Load dataset
    df = pd.read_csv(DATA_PATH)

    # Print column names (temporary, for debugging)
    print("\nColumns in dataset:")
    print(df.columns.tolist())

    # Clean data
    df = clean_data(df)

    # Save cleaned CSV
    save_cleaned_data(df)

    # Load into SQLite
    conn = sqlite3.connect(DB_PATH)

    df.to_sql(
        "sales",
        conn,
        if_exists="replace",
        index=False
    )

    conn.close()

    print("Data inserted successfully.")