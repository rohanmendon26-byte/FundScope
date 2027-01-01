
import requests
import pandas as pd
from pathlib import Path

# Five mutual fund schemes
schemes = {
    "SBI_Bluechip": "119551",
    "ICICI_Bluechip": "120503",
    "Nippon_Large_Cap": "118632",
    "Axis_Bluechip": "119092",
    "Kotak_Bluechip": "120841"
}

output_dir = Path("data/raw")
output_dir.mkdir(parents=True, exist_ok=True)

for scheme_name, amfi_code in schemes.items():

    print(f"\nFetching {scheme_name}...")

    url = f"https://api.mfapi.in/mf/{amfi_code}"

    try:
        response = requests.get(url, timeout=30)
        response.raise_for_status()

        api_data = response.json()

        nav_data = api_data["data"]
        df = pd.DataFrame(nav_data)

        df["amfi_code"] = amfi_code
        df["scheme_name"] = api_data["meta"]["scheme_name"]

        filename = f"{scheme_name}_NAV.csv"
        output_file = output_dir / filename

        df.to_csv(output_file, index=False)

        print("Scheme:", api_data["meta"]["scheme_name"])
        print("Records:", len(df))
        print("Saved:", output_file)

    except Exception as e:
        print(f"Error fetching {scheme_name}: {e}")

print("\nNAV FETCHING PROCESS COMPLETED!")
