
import pandas as pd
import sqlite3
import os

DATA_FOLDER = "data/processed"
DB_PATH = "data/processed/mutual_fund.db"

conn = sqlite3.connect(DB_PATH)

print("===================================")
print(" BLUESTOCK SQL DATA IMPORT")
print("===================================")

total_rows = 0
total_tables = 0

for filename in sorted(os.listdir(DATA_FOLDER)):

    if filename.endswith("_cleaned.csv"):

        filepath = os.path.join(DATA_FOLDER, filename)

        # Read CSV
        df = pd.read_csv(filepath)

        # Generate SQL table name
        table_name = filename.replace(
            "_cleaned.csv", ""
        )

        # Import into SQLite
        df.to_sql(
            table_name,
            conn,
            if_exists="replace",
            index=False
        )

        total_tables += 1
        total_rows += len(df)

        print("\nImported:", filename)
        print("SQL Table:", table_name)
        print("Rows:", len(df))
        print("Status: SUCCESS")

conn.close()

print("\n===================================")
print(" DATABASE IMPORT COMPLETED")
print("===================================")

print("Total tables:", total_tables)
print("Total rows:", total_rows)
