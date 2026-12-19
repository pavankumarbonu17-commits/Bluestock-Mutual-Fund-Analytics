
import sqlite3
import pandas as pd

DB_PATH = "data/processed/mutual_fund.db"

conn = sqlite3.connect(DB_PATH)

print("===================================")
print(" BLUESTOCK SQL ANALYSIS")
print("===================================")

# Query 1: Total mutual funds
query1 = """
SELECT COUNT(*) AS total_funds
FROM "01_fund_master";
"""

print("\n1. TOTAL MUTUAL FUNDS")
print(pd.read_sql_query(query1, conn))

# Query 2: Funds by category
query2 = """
SELECT category, COUNT(*) AS total_funds
FROM "01_fund_master"
GROUP BY category;
"""

print("\n2. FUNDS BY CATEGORY")
print(pd.read_sql_query(query2, conn))

# Query 3: Top 10 funds by 3-year returns
query3 = """
SELECT scheme_name, return_3yr_pct
FROM "07_scheme_performance"
ORDER BY return_3yr_pct DESC
LIMIT 10;
"""

print("\n3. TOP 10 FUNDS BY 3 YEAR RETURNS")
print(pd.read_sql_query(query3, conn).to_string(index=False))

# Query 4: Top fund houses by AUM
query4 = """
SELECT fund_house, aum_crore
FROM "03_aum_by_fund_house"
ORDER BY date DESC, aum_crore DESC
LIMIT 10;
"""

print("\n4. FUND HOUSE AUM")
print(pd.read_sql_query(query4, conn).to_string(index=False))

conn.close()

print("\n===================================")
print(" SQL ANALYSIS COMPLETED")
print("===================================")
