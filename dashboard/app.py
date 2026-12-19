from pathlib import Path

import pandas as pd
import streamlit as st

# -----------------------------------
# 1. PAGE CONFIGURATION
# -----------------------------------
st.set_page_config(
    page_title="Bluestock Mutual Fund Dashboard",
    page_icon="📊",
    layout="wide"
)

# Project folder location
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data" / "processed"

# -----------------------------------
# 2. LOAD DATASETS
# -----------------------------------
DATASETS = {
    "Fund Master": "01_fund_master_cleaned.csv",
    "NAV History": "02_nav_history_cleaned.csv",
    "AUM by Fund House": "03_aum_by_fund_house_cleaned.csv",
    "Monthly SIP Inflows": "04_monthly_sip_inflows_cleaned.csv",
    "Category Inflows": "05_category_inflows_cleaned.csv",
    "Industry Folio Count": "06_industry_folio_count_cleaned.csv",
    "Scheme Performance": "07_scheme_performance_cleaned.csv",
    "Investor Transactions": "08_investor_transactions_cleaned.csv",
    "Portfolio Holdings": "09_portfolio_holdings_cleaned.csv",
    "Benchmark Indices": "10_benchmark_indices_cleaned.csv",
}


@st.cache_data
def load_data():
    data = {}

    for dataset_name, filename in DATASETS.items():
        file_path = DATA_DIR / filename

        if file_path.exists():
            data[dataset_name] = pd.read_csv(file_path)

    return data


data = load_data()


# -----------------------------------
# 3. HELPER FUNCTIONS
# -----------------------------------
def find_column(df, keywords):
    """Find a column whose name contains one of the keywords."""
    for column in df.columns:
        column_name = str(column).lower().replace(" ", "_")

        if any(keyword in column_name for keyword in keywords):
            return column

    return None


def show_chart_message(message):
    st.info(message)


# -----------------------------------
# 4. DASHBOARD HEADER
# -----------------------------------
st.title("📊 Bluestock Mutual Fund Analytics")
st.markdown(
    "### Indian Mutual Fund Market – Data Analysis Dashboard"
)

st.caption(
    "Explore fund information, NAV history, scheme performance, "
    "AUM, SIP inflows and investor transactions."
)

st.divider()


# -----------------------------------
# 5. CHECK DATA AVAILABILITY
# -----------------------------------
if not data:
    st.error(
        "No cleaned CSV files found. Please run the data cleaning "
        "and processing scripts first."
    )
    st.stop()


# -----------------------------------
# 6. KEY PERFORMANCE INDICATORS
# -----------------------------------
fund_df = data.get("Fund Master", pd.DataFrame())
nav_df = data.get("NAV History", pd.DataFrame())
transaction_df = data.get("Investor Transactions", pd.DataFrame())
holdings_df = data.get("Portfolio Holdings", pd.DataFrame())

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("Total Mutual Funds", f"{len(fund_df):,}")

with col2:
    st.metric("NAV Records", f"{len(nav_df):,}")

with col3:
    st.metric("Investor Transactions", f"{len(transaction_df):,}")

with col4:
    st.metric("Portfolio Holdings", f"{len(holdings_df):,}")

st.divider()


# -----------------------------------
# 7. CHARTS SECTION
# -----------------------------------
st.subheader("Market Insights")

chart_col1, chart_col2 = st.columns(2)


# Fund category chart
with chart_col1:
    st.markdown("#### Fund Category Distribution")

    if not fund_df.empty:
        category_col = find_column(
            fund_df,
            ["category", "fund_type", "scheme_category"]
        )

        if category_col:
            category_counts = (
                fund_df[category_col]
                .fillna("Unknown")
                .value_counts()
            )

            st.bar_chart(category_counts)
        else:
            show_chart_message(
                "Category column was not identified in Fund Master."
            )
    else:
        show_chart_message("Fund Master data is unavailable.")


# Scheme performance chart
with chart_col2:
    st.markdown("#### Top 10 Scheme Performers")

    performance_df = data.get(
        "Scheme Performance",
        pd.DataFrame()
    )

    if not performance_df.empty:
        return_col = find_column(
            performance_df,
            ["3_year", "3yr", "three_year", "return"]
        )

        scheme_col = find_column(
            performance_df,
            ["scheme_name", "fund_name", "scheme", "fund"]
        )

        if return_col:
            chart_df = performance_df.copy()
            chart_df[return_col] = pd.to_numeric(
                chart_df[return_col],
                errors="coerce"
            )

            chart_df = chart_df.dropna(subset=[return_col])

            if scheme_col:
                chart_df = chart_df.nlargest(10, return_col)
                chart_df = chart_df.set_index(scheme_col)
                st.bar_chart(chart_df[return_col])
            else:
                st.bar_chart(
                    chart_df.nlargest(10, return_col)[return_col]
                )
        else:
            show_chart_message(
                "A return column was not identified in Scheme Performance."
            )
    else:
        show_chart_message("Scheme Performance data is unavailable.")


st.divider()


# -----------------------------------
# 8. SIP INFLOW ANALYSIS
# -----------------------------------
st.subheader("Monthly SIP Inflow Analysis")

sip_df = data.get("Monthly SIP Inflows", pd.DataFrame())

if not sip_df.empty:
    date_col = find_column(
        sip_df,
        ["date", "month", "period"]
    )

    sip_col = find_column(
        sip_df,
        ["sip_inflow", "inflow"]
    )

    if sip_col:
        sip_chart_df = sip_df.copy()
        sip_chart_df[sip_col] = pd.to_numeric(
            sip_chart_df[sip_col],
            errors="coerce"
        )

        sip_chart_df = sip_chart_df.dropna(subset=[sip_col])

        if date_col:
            sip_chart_df[date_col] = pd.to_datetime(
                sip_chart_df[date_col],
                errors="coerce"
            )

            sip_chart_df = sip_chart_df.dropna(subset=[date_col])
            sip_chart_df = sip_chart_df.sort_values(date_col)
            sip_chart_df = sip_chart_df.set_index(date_col)

        st.line_chart(sip_chart_df[sip_col])
    else:
        show_chart_message(
            "SIP inflow column was not identified."
        )
else:
    show_chart_message("Monthly SIP data is unavailable.")


st.divider()


# -----------------------------------
# 9. FUND HOUSE AUM ANALYSIS
# -----------------------------------
st.subheader("Assets Under Management – Fund Houses")

aum_df = data.get("AUM by Fund House", pd.DataFrame())

if not aum_df.empty:
    aum_col = find_column(
        aum_df,
        ["aum", "assets_under_management"]
    )

    house_col = find_column(
        aum_df,
        ["fund_house", "amc", "house_name"]
    )

    if aum_col:
        aum_chart_df = aum_df.copy()
        aum_chart_df[aum_col] = pd.to_numeric(
            aum_chart_df[aum_col],
            errors="coerce"
        )

        aum_chart_df = aum_chart_df.dropna(subset=[aum_col])

        if house_col:
            latest_col = find_column(
                aum_chart_df,
                ["date", "month", "period"]
            )

            if latest_col:
                aum_chart_df[latest_col] = pd.to_datetime(
                    aum_chart_df[latest_col],
                    errors="coerce"
                )
                aum_chart_df = (
                    aum_chart_df.sort_values(latest_col)
                    .drop_duplicates(subset=[house_col], keep="last")
                )

            aum_chart_df = aum_chart_df.nlargest(10, aum_col)
            aum_chart_df = aum_chart_df.set_index(house_col)

            st.bar_chart(aum_chart_df[aum_col])
        else:
            st.bar_chart(aum_chart_df[aum_col])
    else:
        show_chart_message(
            "AUM column was not identified in the dataset."
        )
else:
    show_chart_message("AUM data is unavailable.")


st.divider()


# -----------------------------------
# 10. DATASET EXPLORER
# -----------------------------------
st.subheader("Explore Mutual Fund Datasets")

selected_dataset = st.selectbox(
    "Select a dataset",
    list(data.keys())
)

selected_df = data[selected_dataset]

st.write(
    f"**Dataset:** {selected_dataset} | "
    f"**Rows:** {len(selected_df):,} | "
    f"**Columns:** {len(selected_df.columns)}"
)

# Search within the selected dataset
search_text = st.text_input(
    "Search in this dataset",
    placeholder="Enter a fund name or keyword..."
)

if search_text:
    mask = selected_df.astype(str).apply(
        lambda column: column.str.contains(
            search_text,
            case=False,
            na=False
        )
    ).any(axis=1)

    display_df = selected_df[mask]
else:
    display_df = selected_df

st.dataframe(
    display_df,
    use_container_width=True,
    hide_index=True
)

st.caption(
    "Bluestock Mutual Fund Capstone Project | "
    "Python • Pandas • SQLite • Streamlit"
)