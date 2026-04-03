import pandas as pd
import sqlite3

# Load dataset
df = pd.read_csv("data/online_retail_II.csv")

# Connecting to DB
conn = sqlite3.connect("ecommerce.db")

# Loading into SQLite
df.to_sql("retail_raw", conn, if_exists="replace", index=False)

conn.close()

print("Data loaded successfully!")