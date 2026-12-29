
from pathlib import Path

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


# -----------------------------------------
# 1. PROJECT PATHS
# -----------------------------------------

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
CHARTS_DIR = BASE_DIR / "charts"

INPUT_FILE = DATA_DIR / "Nashville_Housing.csv"
OUTPUT_FILE = DATA_DIR / "cleaned_nashville_housing.csv"

CHARTS_DIR.mkdir(exist_ok=True)

sns.set_theme(style="whitegrid")


# -----------------------------------------
# 2. LOAD DATASET
# -----------------------------------------

print("\nSTEP 1: LOADING DATASET")

if not INPUT_FILE.exists():
    raise FileNotFoundError(
        f"Dataset not found: {INPUT_FILE}\n"
        "Check that Nashville_Housing.csv is inside the data folder."
    )

df = pd.read_csv(INPUT_FILE, encoding="utf-8-sig")

df.columns = df.columns.str.strip()

print("Dataset loaded successfully!")
print("Original shape:", df.shape)


# -----------------------------------------
# 3. REMOVE DUPLICATES
# -----------------------------------------

print("\nSTEP 2: REMOVING DUPLICATES")

duplicates = df.duplicated().sum()
print("Duplicate rows found:", duplicates)

df = df.drop_duplicates()

print("Shape after removing duplicates:", df.shape)


# -----------------------------------------
# 4. HANDLE MISSING PROPERTY ADDRESSES
# -----------------------------------------

print("\nSTEP 3: HANDLING MISSING VALUES")

if "ParcelID" in df.columns and "PropertyAddress" in df.columns:

    address_map = (
        df.dropna(subset=["PropertyAddress"])
        .drop_duplicates(subset=["ParcelID"])
        .set_index("ParcelID")["PropertyAddress"]
    )

    missing_before = df["PropertyAddress"].isna().sum()

    df["PropertyAddress"] = df["PropertyAddress"].fillna(
        df["ParcelID"].map(address_map)
    )

    missing_after = df["PropertyAddress"].isna().sum()

    print("Property addresses filled:", missing_before - missing_after)


# -----------------------------------------
# 5. STANDARDIZE DATE FORMAT
# -----------------------------------------

print("\nSTEP 4: STANDARDIZING DATES")

if "SaleDate" in df.columns:

    df["SaleDate"] = pd.to_datetime(
        df["SaleDate"],
        errors="coerce"
    )

    print("Date column converted successfully.")


# -----------------------------------------
# 6. STANDARDIZE SOLD AS VACANT
# -----------------------------------------

print("\nSTEP 5: STANDARDIZING TEXT VALUES")

if "SoldAsVacant" in df.columns:

    df["SoldAsVacant"] = (
        df["SoldAsVacant"]
        .astype("string")
        .str.strip()
        .str.upper()
        .replace({
            "Y": "Yes",
            "N": "No",
            "YES": "Yes",
            "NO": "No"
        })
    )

    print("SoldAsVacant values standardized.")


# -----------------------------------------
# 7. SPLIT PROPERTY ADDRESS
# -----------------------------------------

print("\nSTEP 6: SPLITTING PROPERTY ADDRESS")

if "PropertyAddress" in df.columns:

    property_parts = df["PropertyAddress"].str.split(
        ",", n=1, expand=True
    )

    df["PropertyStreet"] = property_parts[0].str.strip()

    if property_parts.shape[1] > 1:
        df["PropertyCity"] = property_parts[1].str.strip()


# -----------------------------------------
# 8. SPLIT OWNER ADDRESS
# -----------------------------------------

print("\nSTEP 7: SPLITTING OWNER ADDRESS")

if "OwnerAddress" in df.columns:

    owner_parts = df["OwnerAddress"].str.split(
        ",", n=2, expand=True
    )

    df["OwnerStreet"] = owner_parts[0].str.strip()

    if owner_parts.shape[1] > 1:
        df["OwnerCity"] = owner_parts[1].str.strip()

    if owner_parts.shape[1] > 2:
        df["OwnerState"] = owner_parts[2].str.strip()


# -----------------------------------------
# 9. REMOVE UNNECESSARY COLUMNS
# -----------------------------------------

print("\nSTEP 8: REMOVING UNNECESSARY COLUMNS")

columns_to_drop = [
    "OwnerAddress",
    "TaxDistrict",
    "PropertyAddress"
]

existing_columns = [
    col for col in columns_to_drop if col in df.columns
]

df = df.drop(columns=existing_columns)

print("Removed columns:", existing_columns)


# -----------------------------------------
# 10. MISSING VALUE REPORT
# -----------------------------------------

print("\nSTEP 9: FINAL MISSING VALUE REPORT")

missing_report = pd.DataFrame({
    "Column": df.columns,
    "MissingValues": df.isnull().sum().values,
    "MissingPercentage": (
        df.isnull().mean().values * 100
    ).round(2)
})

print(missing_report.to_string(index=False))

missing_report.to_csv(
    DATA_DIR / "missing_values_report.csv",
    index=False
)


# -----------------------------------------
# 11. SAVE CLEANED DATASET
# -----------------------------------------

print("\nSTEP 10: SAVING CLEANED DATASET")

df.to_csv(OUTPUT_FILE, index=False)

print("Cleaned dataset saved successfully!")
print("Output file:", OUTPUT_FILE)
print("Final shape:", df.shape)


# -----------------------------------------
# 12. GENERATE CHARTS
# -----------------------------------------

print("\nSTEP 11: GENERATING CHARTS")

# Chart 1: Missing values

missing_data = df.isnull().sum()
missing_data = missing_data[missing_data > 0]

if not missing_data.empty:

    plt.figure(figsize=(12, 6))

    missing_data.sort_values(ascending=False).plot(
        kind="bar"
    )

    plt.title("Missing Values by Column")
    plt.xlabel("Columns")
    plt.ylabel("Number of Missing Values")
    plt.xticks(rotation=45, ha="right")
    plt.tight_layout()

    plt.savefig(
        CHARTS_DIR / "missing_values.png",
        dpi=300
    )

    plt.close()


# Chart 2: Sale price distribution

if "SalePrice" in df.columns:

    sale_price = pd.to_numeric(
        df["SalePrice"].astype(str).str.replace(",", ""),
        errors="coerce"
    )

    plt.figure(figsize=(10, 6))

    sns.histplot(
        sale_price.dropna(),
        bins=40,
        kde=True
    )

    plt.title("Distribution of Sale Prices")
    plt.xlabel("Sale Price")
    plt.ylabel("Number of Properties")
    plt.tight_layout()

    plt.savefig(
        CHARTS_DIR / "sale_price_distribution.png",
        dpi=300
    )

    plt.close()


# Chart 3: Sold as vacant

if "SoldAsVacant" in df.columns:

    plt.figure(figsize=(8, 5))

    df["SoldAsVacant"].value_counts().plot(
        kind="bar"
    )

    plt.title("Properties Sold as Vacant")
    plt.xlabel("Sold As Vacant")
    plt.ylabel("Number of Properties")
    plt.xticks(rotation=0)
    plt.tight_layout()

    plt.savefig(
        CHARTS_DIR / "sold_as_vacant.png",
        dpi=300
    )

    plt.close()


print("\nCharts saved successfully!")


# -----------------------------------------
# 13. FINAL SUMMARY
# -----------------------------------------

print("\n" + "=" * 50)
print("DATA CLEANING COMPLETED SUCCESSFULLY!")
print("=" * 50)

print("Original rows:", duplicates + len(df))
print("Final rows:", len(df))
print("Final columns:", len(df.columns))
print("Cleaned CSV:", OUTPUT_FILE)
print("Charts folder:", CHARTS_DIR)
