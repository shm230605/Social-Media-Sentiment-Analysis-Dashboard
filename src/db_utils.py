import sqlite3
import pandas as pd

def fetch_data():
    conn = sqlite3.connect("data/database.db")
    df = pd.read_sql("SELECT * FROM sentiments", conn)
    conn.close()
    return df

def fetch_summary():
    conn = sqlite3.connect("data/database.db")
    query = """
    SELECT sentiment, COUNT(*) as count
    FROM sentiments
    GROUP BY sentiment
    """
    df = pd.read_sql(query, conn)
    conn.close()
    return df