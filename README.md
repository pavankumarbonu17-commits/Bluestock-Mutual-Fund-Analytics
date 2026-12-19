
# Bluestock Mutual Fund Analytics

## 1. Project Overview

Bluestock Mutual Fund Analytics is a Python-based data analytics project developed as part of an internship. The project focuses on analyzing Indian mutual fund datasets using Python, Pandas, SQL and data visualization techniques.

It provides insights into mutual fund categories, scheme performance, Net Asset Value (NAV), Assets Under Management (AUM), Systematic Investment Plan (SIP) inflows and investor transactions through an interactive Streamlit dashboard.

## 2. Project Objectives

- Analyze Indian mutual fund market datasets.
- Clean and preprocess raw datasets.
- Perform Exploratory Data Analysis (EDA).
- Identify top-performing mutual fund schemes.
- Analyze fund house AUM.
- Study monthly SIP inflow trends.
- Store and analyze data using SQLite.
- Develop an interactive dashboard.

## 3. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Programming |
| Pandas | Data processing |
| NumPy | Numerical operations |
| Matplotlib | Data visualization |
| Seaborn | Statistical visualization |
| SQLite | Database management |
| SQL | Data querying |
| Streamlit | Interactive dashboard |

## 4. Project Features

1. Data ingestion from 10 datasets.
2. Data cleaning and preprocessing.
3. Exploratory Data Analysis.
4. Mutual fund category distribution.
5. Top 10 scheme performance analysis.
6. Monthly SIP inflow analysis.
7. Fund house AUM analysis.
8. SQLite database integration.
9. SQL-based analysis.
10. Interactive Streamlit dashboard.
11. Dataset explorer with search functionality.

## 5. Dataset Information

The project uses 10 mutual fund datasets.

| No. | Dataset |
|---|---|
| 1 | Fund Master |
| 2 | NAV History |
| 3 | AUM by Fund House |
| 4 | Monthly SIP Inflows |
| 5 | Category Inflows |
| 6 | Industry Folio Count |
| 7 | Scheme Performance |
| 8 | Investor Transactions |
| 9 | Portfolio Holdings |
| 10 | Benchmark Indices |

Total imported database records: 87,533.

## 6. Project Structure

```text
Bluestock_MF_Project/
|
|-- dashboard/
|   |-- app.py
|   |-- app_backup.py
|   |-- components/
|
|-- data/
|   |-- raw/
|   |-- processed/
|       |-- cleaned CSV files
|       |-- mutual_fund.db
|
|-- scripts/
|   |-- check_datasets.py
|   |-- data_ingestion.py
|   |-- data_cleaning.py
|   |-- eda_analysis.py
|   |-- data_visualization.py
|   |-- database_setup.py
|   |-- import_to_database.py
|   |-- sql_analysis.py
|
|-- reports/
|   |-- visualizations/
|
|-- requirements.txt
|-- README.md
