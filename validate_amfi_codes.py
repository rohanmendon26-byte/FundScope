
import pandas as pd

# Load datasets
fund_master = pd.read_csv("data/raw/01_fund_master.csv")
nav_history = pd.read_csv("data/raw/02_nav_history.csv")

# Get unique AMFI codes
fund_codes = set(fund_master["amfi_code"])
nav_codes = set(nav_history["amfi_code"])

# Find missing and extra codes
missing_codes = fund_codes - nav_codes
extra_codes = nav_codes - fund_codes

print("=" * 50)
print("AMFI CODE VALIDATION")
print("=" * 50)

print("Unique codes in Fund Master:", len(fund_codes))
print("Unique codes in NAV History:", len(nav_codes))

print("\nCodes missing from NAV History:")
print(missing_codes if missing_codes else "None")

print("\nExtra codes in NAV History:")
print(extra_codes if extra_codes else "None")

# Overall result
if not missing_codes and not extra_codes:
    print("\nVALIDATION PASSED!")
else:
    print("\nVALIDATION FAILED!")

# Data quality summary
print("\nDATA QUALITY SUMMARY")
print("-" * 50)
print("Fund Master rows:", len(fund_master))
print("NAV History rows:", len(nav_history))
print("Missing values in Fund Master:", fund_master.isnull().sum().sum())
print("Missing values in NAV History:", nav_history.isnull().sum().sum())
print("Duplicate rows in Fund Master:", fund_master.duplicated().sum())
print("Duplicate rows in NAV History:", nav_history.duplicated().sum())
