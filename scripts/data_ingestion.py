
import pandas as pd
import os

RAW_FOLDER = "data/raw"
OUTPUT_FOLDER = "data/processed"

os.makedirs(OUTPUT_FOLDER, exist_ok=True)

print("===================================")
print(" BLUESTOCK DATA INGESTION")
print("===================================")

summary = []

for filename in sorted(os.listdir(RAW_FOLDER)):

    if filename.endswith(".csv"):

        filepath = os.path.join(RAW_FOLDER, filename)

        try:
            df = pd.read_csv(filepath)

            summary.append({
                "file_name": filename,
                "rows": len(df),
                "columns": len(df.columns),
                "missing_values": int(df.isnull().sum().sum()),
                "duplicate_rows": int(df.duplicated().sum()),
                "status": "SUCCESS"
            })

            print("\nDataset:", filename)
            print("Rows:", len(df))
            print("Columns:", len(df.columns))
            print("Loaded: SUCCESS")

        except Exception as e:
            print("ERROR:", filename, e)

summary_df = pd.DataFrame(summary)

output_path = os.path.join(
    OUTPUT_FOLDER,
    "data_ingestion_summary.csv"
)

summary_df.to_csv(output_path, index=False)

print("\nTotal datasets:", len(summary_df))
print("Total rows:", summary_df["rows"].sum())
print("Summary saved:", output_path)
