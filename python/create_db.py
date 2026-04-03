import sqlite3

conn = sqlite3.connect("ecommerce.db")

cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS retail_raw (
    InvoiceNo TEXT,
    StockCode TEXT,
    Description TEXT,
    Quantity INTEGER,
    InvoiceDate TEXT,
    UnitPrice REAL,
    CustomerID INTEGER,
    Country TEXT
);
""")

conn.commit()
conn.close()

print("Database and table created successfully!")