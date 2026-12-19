
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

folder = "data/processed"
output = "reports/visualizations"

os.makedirs(output, exist_ok=True)

sns.set_theme(style="whitegrid")

# 1. Fund Category Distribution
funds = pd.read_csv(
    f"{folder}/01_fund_master_cleaned.csv"
)

plt.figure(figsize=(8, 5))

sns.countplot(
    data=funds,
    x="category"
)

plt.title("Mutual Fund Category Distribution")
plt.xlabel("Fund Category")
plt.ylabel("Number of Funds")

plt.tight_layout()
plt.savefig(f"{output}/fund_category.png")
plt.close()


# 2. Top 10 Funds by 3-Year Returns
performance = pd.read_csv(
    f"{folder}/07_scheme_performance_cleaned.csv"
)

top10 = performance.nlargest(
    10, "return_3yr_pct"
).sort_values("return_3yr_pct")

plt.figure(figsize=(12, 7))

sns.barplot(
    data=top10,
    x="return_3yr_pct",
    y="scheme_name"
)

plt.title("Top 10 Mutual Funds - 3 Year Returns")
plt.xlabel("3-Year Return (%)")
plt.ylabel("Scheme Name")

plt.tight_layout()
plt.savefig(f"{output}/top10_returns.png")
plt.close()


# 3. Monthly SIP Inflow Trend
sip = pd.read_csv(
    f"{folder}/04_monthly_sip_inflows_cleaned.csv"
)

sip = sip.sort_values("month")

plt.figure(figsize=(12, 6))

sns.lineplot(
    data=sip,
    x="month",
    y="sip_inflow_crore",
    marker="o"
)

plt.title("Monthly SIP Inflow Trend")
plt.xlabel("Month")
plt.ylabel("SIP Inflow (Crore)")

plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig(f"{output}/sip_trend.png")
plt.close()


# 4. Fund House AUM Comparison
aum = pd.read_csv(
    f"{folder}/03_aum_by_fund_house_cleaned.csv"
)

latest_date = aum["date"].max()

latest_aum = aum[
    aum["date"] == latest_date
].nlargest(10, "aum_crore")

plt.figure(figsize=(12, 7))

sns.barplot(
    data=latest_aum,
    x="aum_crore",
    y="fund_house"
)

plt.title("Top 10 Fund Houses by AUM")
plt.xlabel("AUM (Crore)")
plt.ylabel("Fund House")

plt.tight_layout()
plt.savefig(f"{output}/fund_house_aum.png")
plt.close()


print("===================================")
print(" DATA VISUALIZATION COMPLETED")
print("===================================")

print("4 Graphs successfully generated.")

print("Saved in:", output)
