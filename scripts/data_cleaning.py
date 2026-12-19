
import pandas as pd
import os

RAW_FOLDER = "data/raw"
OUTPUT_FOLDER = "data/processed"

os.makedirs(OUTPUT_FOLDER, exist_ok=True)

print("====================================")
print(" BLUESTOCK DATA CLEANING")
print("====================================")

for filename in sorted(os.listdir(RAW_FOLDER)):

    if filename.endswith(".csv"):

        filepath = os.path.join(RAW_FOLDER, filename)

        df = pd.read_csv(filepath)

        print("\nDataset:", filename)
        print("Original rows:", len(df))
        print("Missing values:", df.isnull().sum().sum())

        # Remove exact duplicate rows
        df = df.drop_duplicates()

        # Save missing-value report before cleaning
        missing = df.isnull().sum()

        if missing.sum() > 0:
            print("Columns with missing values:")
            print(missing[missing > 0])

        # Save cleaned dataset without filling unknown values
        output_path = os.path.join(
            OUTPUT_FOLDER,
            filename.replace(".csv", "_cleaned.csv")
        )

        df.to_csv(output_path, index=False)

        print("Cleaned rows:", len(df))
        print("Saved:", output_path)

print("\n====================================")
print(" DATA CLEANING COMPLETED")
print("====================================")
