
import pandas as pd
import os

folder = "data/raw"

print("===================================")
print(" BLUESTOCK DATASET VERIFICATION")
print("===================================")

for file in sorted(os.listdir(folder)):

    if file.endswith(".csv"):

        path = os.path.join(folder, file)

        try:
            df = pd.read_csv(path)

            print("\nFile Name:", file)
            print("Rows:", df.shape[0])
            print("Columns:", df.shape[1])
            print("Column Names:", list(df.columns))
            print("Status: SUCCESS")

        except Exception as e:
            print("\nFile:", file)
            print("Status: FAILED")
            print("Error:", e)

print("\n===================================")
print(" DATASET VERIFICATION COMPLETED")
print("===================================")
