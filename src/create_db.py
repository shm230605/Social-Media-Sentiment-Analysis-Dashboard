import sqlite3
import pandas as pd

conn = sqlite3.connect("data/database.db")

df = pd.read_csv("data/raw_data.csv")

df.to_sql("sentiments", conn, if_exists="replace", index=False)

print("✅ Database with platforms & brands created!")

conn.close()