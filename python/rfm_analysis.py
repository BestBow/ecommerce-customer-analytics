import pandas as pd
import sqlite3
import matplotlib.pyplot as plt

conn = sqlite3.connect("ecommerce.db")

df = pd.read_sql("SELECT * FROM rfm", conn)

print(df.head())

# ---------------------------
# VISUALIZATION 1: Recency Distribution
# ---------------------------
df['recency'].hist()
plt.title("Customer Recency Distribution")
plt.xlabel("Days Since Last Purchase")
plt.ylabel("Number of Customers")
plt.show()

# ---------------------------
# VISUALIZATION 2: Segment Distribution
# ---------------------------
df_segment = pd.read_sql("""
SELECT 
    CASE 
        WHEN recency < 30 AND frequency > 10 AND monetary > 5000 THEN 'High Value'
        WHEN recency < 60 AND frequency > 5 THEN 'Loyal'
        WHEN recency < 120 THEN 'Potential'
        ELSE 'At Risk'
    END AS segment
FROM rfm
""", conn)

df_segment['segment'].value_counts().plot(kind='bar')
plt.title("Customer Segmentation")
plt.xlabel("Segment")
plt.ylabel("Number of Customers")
plt.show()

conn.close()