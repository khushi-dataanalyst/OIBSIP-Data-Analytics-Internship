
# ============================================================
# OASIS INFOBYTE DATA ANALYTICS INTERNSHIP
# TASK 1: EXPLORATORY DATA ANALYSIS ON RETAIL SALES DATA
# ============================================================
#
# Project: Retail Sales EDA
# Tools: Python, Pandas, NumPy, Matplotlib, Seaborn
#
# This script performs:
# 1. Dataset Loading
# 2. Dataset Inspection
# 3. Data Quality Analysis
# 4. Data Cleaning
# 5. Descriptive Statistics
# 6. Monthly Sales Analysis
# 7. Quarterly Sales Analysis
# 8. Gender Analysis
# 9. Age Group Analysis
# 10. Product Category Analysis
# 11. Revenue Analysis
# 12. Correlation Analysis
# 13. Additional Visualisations
# 14. Business Insights and Recommendations
#
# ============================================================


# ============================
# 1. IMPORT LIBRARIES
# ============================

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path
import warnings

warnings.filterwarnings("ignore")

sns.set_theme(style="whitegrid")

print("\n")
print("=" * 60)
print("       OASIS INFOBYTE - RETAIL SALES EDA")
print("=" * 60)


# ============================
# 2. PROJECT PATHS
# ============================

BASE_DIR = Path(__file__).resolve().parent

DATA_DIR = BASE_DIR / "data"
CHARTS_DIR = BASE_DIR / "charts"

DATA_FILE = DATA_DIR / "retail_sales_dataset.csv"
CLEANED_FILE = DATA_DIR / "cleaned_retail_sales.csv"

DATA_DIR.mkdir(exist_ok=True)
CHARTS_DIR.mkdir(exist_ok=True)


# ============================
# 3. LOAD DATASET
# ============================

print("\n========== DATASET LOADING ==========")

if not DATA_FILE.exists():
    raise FileNotFoundError(
        f"Dataset not found: {DATA_FILE}\n"
        "Please place retail_sales_dataset.csv inside the data folder."
    )

df = pd.read_csv(DATA_FILE)

print("\nDATASET LOADED SUCCESSFULLY")

print("\nFirst 5 Rows:")
print(df.head())

print("\nDataset Shape:")
print(df.shape)

print("\nColumn Names:")
print(df.columns.tolist())


# ============================
# 4. DATASET INFORMATION
# ============================

print("\n========== DATASET INFORMATION ==========")

print("\nDataset Information:")
df.info()

print("\nStatistical Summary:")
print(df.describe())


# ============================
# 5. DATA QUALITY ANALYSIS
# ============================

print("\n========== DATA QUALITY ANALYSIS ==========")

print("\nMissing Values:")
print(df.isnull().sum())

print("\nTotal Missing Values:")
print(df.isnull().sum().sum())

print("\nDuplicate Records:")
print(df.duplicated().sum())

print("\nColumn Data Types:")
print(df.dtypes)


# ============================
# 6. DATE CONVERSION
# ============================

print("\n========== DATE CONVERSION ==========")

df["Date"] = pd.to_datetime(
    df["Date"],
    errors="coerce"
)

print("\nDate Data Type:")
print(df["Date"].dtype)

print("\nInvalid Dates:")
print(df["Date"].isnull().sum())

print("\nEarliest Transaction Date:")
print(df["Date"].min())

print("\nLatest Transaction Date:")
print(df["Date"].max())


# ============================
# 7. SALES VALIDATION
# ============================

print("\n========== SALES VALIDATION ==========")

df["Expected Amount"] = (
    df["Quantity"] * df["Price per Unit"]
)

incorrect_sales = df[
    df["Total Amount"] != df["Expected Amount"]
]

print("\nIncorrect Sales Records:")
print(len(incorrect_sales))

print("\nZero or Negative Quantities:")
print((df["Quantity"] <= 0).sum())

print("\nZero or Negative Prices:")
print((df["Price per Unit"] <= 0).sum())

print("\nZero or Negative Sales:")
print((df["Total Amount"] <= 0).sum())


# ============================
# 8. DATA CLEANING
# ============================

print("\n========== DATA CLEANING ==========")

original_records = len(df)

cleaned_df = df.copy()

# Remove duplicate records
cleaned_df.drop_duplicates(inplace=True)

# Remove records with invalid dates
cleaned_df.dropna(subset=["Date"], inplace=True)

# Standardise text columns
text_columns = [
    "Customer ID",
    "Gender",
    "Product Category"
]

for column in text_columns:
    cleaned_df[column] = (
        cleaned_df[column]
        .astype("string")
        .str.strip()
    )

cleaned_df["Gender"] = (
    cleaned_df["Gender"].str.title()
)

cleaned_df["Product Category"] = (
    cleaned_df["Product Category"].str.title()
)

# Remove invalid numerical records
cleaned_df = cleaned_df[
    (cleaned_df["Age"] > 0) &
    (cleaned_df["Quantity"] > 0) &
    (cleaned_df["Price per Unit"] > 0) &
    (cleaned_df["Total Amount"] > 0)
].copy()

# Remove temporary validation column
cleaned_df.drop(
    columns=["Expected Amount"],
    inplace=True,
    errors="ignore"
)

print("\nDATA CLEANING COMPLETED")

print("Original Records:", original_records)
print("Cleaned Records:", len(cleaned_df))
print("Removed Records:", original_records - len(cleaned_df))

print("\nMissing Values After Cleaning:")
print(cleaned_df.isnull().sum())

cleaned_df.to_csv(CLEANED_FILE, index=False)

print("\nCleaned Dataset Saved:")
print(CLEANED_FILE)


# Use cleaned dataset for all remaining analysis
df = cleaned_df.copy()


# ============================
# 9. DESCRIPTIVE STATISTICS
# ============================

print("\n========== DESCRIPTIVE STATISTICS ==========")

numeric_columns = [
    "Age",
    "Quantity",
    "Price per Unit",
    "Total Amount"
]

print("\nMEAN:")
print(df[numeric_columns].mean())

print("\nMEDIAN:")
print(df[numeric_columns].median())

print("\nMODE:")
print(df[numeric_columns].mode().iloc[0])

print("\nSTANDARD DEVIATION:")
print(df[numeric_columns].std())

print("\nCOMPLETE STATISTICAL SUMMARY:")
print(df[numeric_columns].describe())


# ============================
# 10. MONTHLY SALES ANALYSIS
# ============================

print("\n========== MONTHLY SALES ANALYSIS ==========")

monthly_sales = (
    df.set_index("Date")
    .resample("MS")["Total Amount"]
    .sum()
)

print("\nMonthly Sales:")
print(monthly_sales)

plt.figure(figsize=(12, 6))

plt.plot(
    monthly_sales.index,
    monthly_sales.values,
    marker="o",
    linewidth=2
)

plt.title("Monthly Retail Sales Trend")
plt.xlabel("Month")
plt.ylabel("Total Sales (₹)")
plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig(
    CHARTS_DIR / "monthly_sales_trend.png",
    dpi=300
)

plt.close()


# ============================
# 11. QUARTERLY SALES ANALYSIS
# ============================

print("\n========== QUARTERLY SALES ANALYSIS ==========")

quarterly_sales = (
    df.set_index("Date")
    .resample("QS")["Total Amount"]
    .sum()
)

quarter_labels = (
    quarterly_sales.index.to_period("Q").astype(str)
)

print("\nQuarterly Sales:")
print(quarterly_sales)

plt.figure(figsize=(10, 6))

plt.bar(
    quarter_labels,
    quarterly_sales.values
)

plt.title("Quarterly Retail Sales")
plt.xlabel("Quarter")
plt.ylabel("Total Sales (₹)")
plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig(
    CHARTS_DIR / "quarterly_sales.png",
    dpi=300
)

plt.close()


# ============================
# 12. GENDER DISTRIBUTION
# ============================

print("\n========== GENDER ANALYSIS ==========")

gender_count = df["Gender"].value_counts()

print("\nNumber of Transactions by Gender:")
print(gender_count)

gender_revenue = (
    df.groupby("Gender")["Total Amount"]
    .sum()
    .sort_values(ascending=False)
)

print("\nRevenue by Gender:")
print(gender_revenue)

gender_average = (
    df.groupby("Gender")["Total Amount"]
    .mean()
)

print("\nAverage Transaction Amount by Gender:")
print(gender_average)

plt.figure(figsize=(8, 6))

gender_count.plot(
    kind="bar"
)

plt.title("Customer Transactions by Gender")
plt.xlabel("Gender")
plt.ylabel("Number of Transactions")
plt.xticks(rotation=0)
plt.tight_layout()

plt.savefig(
    CHARTS_DIR / "gender_distribution.png",
    dpi=300
)

plt.close()


# Gender Revenue Chart

plt.figure(figsize=(8, 6))

gender_revenue.plot(
    kind="bar"
)

plt.title("Revenue by Gender")
plt.xlabel("Gender")
plt.ylabel("Revenue (₹)")
plt.xticks(rotation=0)
plt.tight_layout()

plt.savefig(
    CHARTS_DIR / "gender_revenue.png",
    dpi=300
)

plt.close()


# ============================
# 13. AGE GROUP ANALYSIS
# ============================

print("\n========== AGE GROUP ANALYSIS ==========")

age_bins = [0, 20, 30, 40, 50, 60, 100]

age_labels = [
    "Below 20",
    "21-30",
    "31-40",
    "41-50",
    "51-60",
    "Above 60"
]

df["Age Group"] = pd.cut(
    df["Age"],
    bins=age_bins,
    labels=age_labels,
    include_lowest=True
)

age_group_count = (
    df["Age Group"]
    .value_counts()
    .sort_index()
)

print("\nCustomer Transactions by Age Group:")
print(age_group_count)

age_group_revenue = (
    df.groupby(
        "Age Group",
        observed=False
    )["Total Amount"]
    .sum()
)

print("\nRevenue by Age Group:")
print(age_group_revenue)

age_group_average = (
    df.groupby(
        "Age Group",
        observed=False
    )["Total Amount"]
    .mean()
)

print("\nAverage Transaction Amount by Age Group:")
print(age_group_average)


# Age Distribution Chart

plt.figure(figsize=(10, 6))

age_group_count.plot(
    kind="bar"
)

plt.title("Customer Age Group Distribution")
plt.xlabel("Age Group")
plt.ylabel("Number of Transactions")
plt.xticks(rotation=30)
plt.tight_layout()

plt.savefig(
    CHARTS_DIR / "age_group_distribution.png",
    dpi=300
)

plt.close()


# Age Group Revenue Chart

plt.figure(figsize=(10, 6))

age_group_revenue.plot(
    kind="bar"
)

plt.title("Revenue by Age Group")
plt.xlabel("Age Group")
plt.ylabel("Revenue (₹)")
plt.xticks(rotation=30)
plt.tight_layout()

plt.savefig(
    CHARTS_DIR / "age_group_revenue.png",
    dpi=300
)

plt.close()


# ============================
# 14. AGE DISTRIBUTION
# ============================

print("\n========== AGE DISTRIBUTION ==========")

print("\nAge Statistics:")
print(df["Age"].describe())

plt.figure(figsize=(10, 6))

sns.histplot(
    data=df,
    x="Age",
    bins=15,
    kde=True
)

plt.title("Customer Age Distribution")
plt.xlabel("Age")
plt.ylabel("Frequency")
plt.tight_layout()

plt.savefig(
    CHARTS_DIR / "age_distribution.png",
    dpi=300
)

plt.close()


# ============================
# 15. PRODUCT CATEGORY ANALYSIS
# ============================

print("\n========== PRODUCT CATEGORY ANALYSIS ==========")

category_count = (
    df["Product Category"]
    .value_counts()
)

print("\nTransactions by Product Category:")
print(category_count)

category_revenue = (
    df.groupby("Product Category")["Total Amount"]
    .sum()
    .sort_values(ascending=False)
)

print("\nRevenue by Product Category:")
print(category_revenue)

category_quantity = (
    df.groupby("Product Category")["Quantity"]
    .sum()
    .sort_values(ascending=False)
)

print("\nQuantity Sold by Product Category:")
print(category_quantity)

category_average = (
    df.groupby("Product Category")["Total Amount"]
    .mean()
    .sort_values(ascending=False)
)

print("\nAverage Transaction Amount by Category:")
print(category_average)


# Category Revenue Chart

plt.figure(figsize=(10, 6))

category_revenue.plot(
    kind="bar"
)

plt.title("Revenue by Product Category")
plt.xlabel("Product Category")
plt.ylabel("Revenue (₹)")
plt.xticks(rotation=30)
plt.tight_layout()

plt.savefig(
    CHARTS_DIR / "category_revenue.png",
    dpi=300
)

plt.close()


# Category Quantity Chart

plt.figure(figsize=(10, 6))

category_quantity.plot(
    kind="bar"
)

plt.title("Quantity Sold by Product Category")
plt.xlabel("Product Category")
plt.ylabel("Total Quantity Sold")
plt.xticks(rotation=30)
plt.tight_layout()

plt.savefig(
    CHARTS_DIR / "category_quantity.png",
    dpi=300
)

plt.close()


# Category Transaction Chart

plt.figure(figsize=(10, 6))

category_count.plot(
    kind="pie",
    autopct="%1.1f%%",
    startangle=90
)

plt.title("Transactions by Product Category")
plt.ylabel("")
plt.tight_layout()

plt.savefig(
    CHARTS_DIR / "category_distribution.png",
    dpi=300
)

plt.close()


# ============================
# 16. TOP 10 CUSTOMERS
# ============================

print("\n========== TOP 10 CUSTOMERS ==========")

top_customers = (
    df.groupby("Customer ID")["Total Amount"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

print("\nTop 10 Customers by Revenue:")
print(top_customers)

plt.figure(figsize=(12, 6))

top_customers.sort_values().plot(
    kind="barh"
)

plt.title("Top 10 Customers by Revenue")
plt.xlabel("Revenue (₹)")
plt.ylabel("Customer ID")
plt.tight_layout()

plt.savefig(
    CHARTS_DIR / "top_10_customers.png",
    dpi=300
)

plt.close()


# ============================
# 17. CORRELATION ANALYSIS
# ============================

print("\n========== CORRELATION ANALYSIS ==========")

correlation_columns = [
    "Age",
    "Quantity",
    "Price per Unit",
    "Total Amount"
]

correlation_matrix = (
    df[correlation_columns]
    .corr()
)

print("\nCorrelation Matrix:")
print(correlation_matrix)

plt.figure(figsize=(9, 6))

sns.heatmap(
    correlation_matrix,
    annot=True,
    cmap="coolwarm",
    fmt=".2f",
    linewidths=0.5
)

plt.title("Retail Sales Correlation Heatmap")
plt.tight_layout()

plt.savefig(
    CHARTS_DIR / "correlation_heatmap.png",
    dpi=300
)

plt.close()


# ============================
# 18. ADDITIONAL VISUALISATION
# ============================

print("\n========== ADDITIONAL VISUALISATION ==========")

plt.figure(figsize=(10, 6))

sns.boxplot(
    data=df,
    x="Product Category",
    y="Total Amount"
)

plt.title("Sales Distribution by Product Category")
plt.xlabel("Product Category")
plt.ylabel("Transaction Amount (₹)")
plt.xticks(rotation=30)
plt.tight_layout()

plt.savefig(
    CHARTS_DIR / "category_sales_boxplot.png",
    dpi=300
)

plt.close()


# ============================
# 19. KEY BUSINESS INSIGHTS
# ============================

print("\n========== KEY BUSINESS INSIGHTS ==========")

total_revenue = df["Total Amount"].sum()

total_transactions = len(df)

average_transaction = df["Total Amount"].mean()

best_month = monthly_sales.idxmax()

best_month_sales = monthly_sales.max()

lowest_month = monthly_sales.idxmin()

lowest_month_sales = monthly_sales.min()

best_quarter = quarterly_sales.idxmax()

best_quarter_sales = quarterly_sales.max()

best_category = category_revenue.idxmax()

best_category_revenue = category_revenue.max()

best_gender = gender_revenue.idxmax()

best_gender_revenue = gender_revenue.max()

best_age_group = age_group_revenue.idxmax()

best_age_revenue = age_group_revenue.max()

print("\nTotal Revenue: ₹", total_revenue)

print("Total Transactions:", total_transactions)

print("Average Transaction Amount: ₹", round(average_transaction, 2))

print(
    "\nHighest Sales Month:",
    best_month.strftime("%B %Y"),
    "- ₹",
    best_month_sales
)

print(
    "\nLowest Sales Month:",
    lowest_month.strftime("%B %Y"),
    "- ₹",
    lowest_month_sales
)

print(
    "\nHighest Sales Quarter:",
    best_quarter.to_period("Q"),
    "- ₹",
    best_quarter_sales
)

print(
    "\nBest Performing Category:",
    best_category,
    "- ₹",
    best_category_revenue
)

print(
    "\nHighest Revenue Gender Group:",
    best_gender,
    "- ₹",
    best_gender_revenue
)

print(
    "\nHighest Revenue Age Group:",
    best_age_group,
    "- ₹",
    best_age_revenue
)


# ============================
# 20. BUSINESS RECOMMENDATIONS
# ============================

print("\n========== BUSINESS RECOMMENDATIONS ==========")

print("""
1. SALES TREND:
   Study the months with higher sales and plan suitable
   promotional campaigns during weaker sales periods.

2. PRODUCT CATEGORY:
   Focus on popular product categories and analyse which
   categories generate the highest revenue.

3. CUSTOMER SEGMENTATION:
   Use age-group and gender analysis to design targeted
   marketing campaigns.

4. CUSTOMER RETENTION:
   Identify high-value customers and introduce loyalty
   rewards or personalised offers.

5. SALES MONITORING:
   Track monthly and quarterly performance regularly
   to identify changes in customer demand.
""")


# ============================
# 21. SAVE FINAL ANALYSIS DATA
# ============================

print("\n========== SAVING ANALYSIS DATA ==========")

category_revenue.to_csv(
    DATA_DIR / "category_revenue.csv"
)

monthly_sales.to_csv(
    DATA_DIR / "monthly_sales.csv"
)

quarterly_sales.to_csv(
    DATA_DIR / "quarterly_sales.csv"
)

gender_revenue.to_csv(
    DATA_DIR / "gender_revenue.csv"
)

age_group_revenue.to_csv(
    DATA_DIR / "age_group_revenue.csv"
)

top_customers.to_csv(
    DATA_DIR / "top_10_customers.csv"
)


# ============================
# 22. FINAL PROJECT SUMMARY
# ============================

print("\n")
print("=" * 60)
print("       RETAIL SALES EDA COMPLETED SUCCESSFULLY")
print("=" * 60)

print("\nPROJECT OUTPUTS")

print("\nCleaned Dataset:")
print("1. cleaned_retail_sales.csv")

print("\nAnalysis CSV Files:")
print("2. category_revenue.csv")
print("3. monthly_sales.csv")
print("4. quarterly_sales.csv")
print("5. gender_revenue.csv")
print("6. age_group_revenue.csv")
print("7. top_10_customers.csv")

print("\nCharts Generated:")
for chart_file in sorted(CHARTS_DIR.glob("*.png")):
    print("-", chart_file.name)

print("\nAll analysis operations completed!")
print("=" * 60)
