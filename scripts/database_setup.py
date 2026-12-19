import sqlite3
import os

# Project database location
DB_PATH = "data/processed/mutual_fund.db"

# Create database folder if not exists
os.makedirs("data/processed", exist_ok=True)

# Connect to SQLite database
conn = sqlite3.connect(DB_PATH)
cursor = conn.cursor()

print("Database connected successfully!")

# Create a table to store fund master data
cursor.execute("""
CREATE TABLE IF NOT EXISTS fund_master (
    scheme_code INTEGER,
    scheme_name TEXT,
    fund_house TEXT,
    category TEXT
)
""")

conn.commit()
conn.close()

print("Fund master table created successfully!")
print("Database location:", DB_PATH)