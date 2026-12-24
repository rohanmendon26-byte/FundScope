
import pandas as pd
from pathlib import Path

processed_dir = Path("data/processed")

files = sorted(processed_dir.glob("*.csv"))

for file in files:
    df = pd.read_csv(file)

    print("\n" + "=" * 60)
    print("FILE:", file.name)
    print("=" * 60)
    print("Columns:", df.columns.tolist())
    print("Shape:", df.shape)
    print("Data types:")
    print(df.dtypes)
