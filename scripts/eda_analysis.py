
import pandas as pd
import os

folder = "data/processed"

print("===================================")
print(" BLUESTOCK EXPLORATORY DATA ANALYSIS")
print("===================================")

# 1. Fund category analysis
funds = pd.read_csv(
    f"{folder}/01_fund_master_cleaned.csv"
)

print("\n1. FUND CATEGORY DISTRIBUTION")

print(funds["category"].value_counts())

# 2. Scheme performance analysis
performance = pd.read_csv(
    f"{folder}/07_scheme_performance_cleaned.csv"
)

print("\n2. TOP 10 FUNDS BY 3 YEAR RETURNS")

top_funds = performance.sort_values(
    by="return_3yr_pct",
    ascending=False
)

print(
    top_funds[
        ["scheme_name", "return_3yr_pct"]
    ].head(10).to_string(index=False)
)

# 3. SIP inflow analysis
sip = pd.read_csv(
    f"{folder}/04_monthly_sip_inflows_cleaned.csv"
)

print("\n3. SIP INFLOW ANALYSIS")

print("Average SIP inflow:",
      sip["sip_inflow_crore"].mean())

print("Maximum SIP inflow:",
      sip["sip_inflow_crore"].max())

# 4. Fund house AUM analysis
aum = pd.read_csv(
    f"{folder}/03_aum_by_fund_house_cleaned.csv"
)

print("\n4. TOP FUND HOUSES BY LATEST AUM")

latest_date = aum["date"].max()

latest_aum = aum[aum["date"] == latest_date]

print(
    latest_aum.sort_values(
        by="aum_crore",
        ascending=False
    )[["fund_house", "aum_crore"]]
    .head(10).to_string(index=False)
)

print("\n===================================")
print(" EDA ANALYSIS COMPLETED")
print("===================================")
