
import pandas as pd

file_path = "data/raw/07_scheme_performance.csv"

df = pd.read_csv(file_path)

print("DATASET SHAPE:", df.shape)

print("\nCOLUMN NAMES:")
print(df.columns.tolist())

print("\nDATA TYPES:")
print(df.dtypes)

print("\nEXPENSE RATIO SUMMARY:")
print(df["expense_ratio_pct"].describe())

print("\nEXPENSE RATIO VALUES:")
print(df["expense_ratio_pct"].value_counts().head(15))

print("\nRETURN METRICS SUMMARY:")
return_columns = [
    "return_1yr_pct",
    "return_3yr_pct",
    "return_5yr_pct",
    "benchmark_3yr_pct"
]

print(df[return_columns].describe())

print("\nMISSING VALUES:")
print(df.isnull().sum())
