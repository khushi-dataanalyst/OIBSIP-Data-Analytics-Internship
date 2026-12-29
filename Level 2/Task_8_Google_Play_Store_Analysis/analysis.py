
import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# ==================================================
# GOOGLE PLAY STORE DATA ANALYSIS
# ==================================================

os.makedirs("charts", exist_ok=True)
os.makedirs("data", exist_ok=True)

print("=" * 60)
print("GOOGLE PLAY STORE DATA ANALYSIS")
print("=" * 60)

# --------------------------------------------------
# STEP 1: LOAD DATASET
# --------------------------------------------------

print("\nSTEP 1: LOADING DATASET")

df = pd.read_csv(
    "data/googleplaystore.csv",
    on_bad_lines="skip"
)

print("Dataset loaded successfully!")
print("Original dataset shape:", df.shape)

print("\nFirst five records:")
print(df.head())

# --------------------------------------------------
# STEP 2: UNDERSTAND DATASET
# --------------------------------------------------

print("\nSTEP 2: DATASET INFORMATION")

print("\nColumn names:")
print(df.columns.tolist())

print("\nDataset information:")
df.info()

print("\nMissing values:")
print(df.isnull().sum())

print("\nDuplicate records:", df.duplicated().sum())

# --------------------------------------------------
# STEP 3: DATA CLEANING
# --------------------------------------------------

print("\nSTEP 3: DATA CLEANING")

# Remove duplicate rows
df = df.drop_duplicates().copy()

# Clean category names
df["Category"] = df["Category"].astype("string").str.strip()

# Remove invalid category rows
df = df.dropna(subset=["App", "Category"])

# Remove invalid category value
df = df[df["Category"] != ""]

# Convert Rating to numeric
df["Rating"] = pd.to_numeric(
    df["Rating"],
    errors="coerce"
)

# Remove ratings outside valid range
df.loc[
    (df["Rating"] < 1) | (df["Rating"] > 5),
    "Rating"
] = np.nan

# Convert Reviews to numeric
df["Reviews"] = pd.to_numeric(
    df["Reviews"].astype(str).str.replace(",", "", regex=False),
    errors="coerce"
)

# Convert Installs to numeric
df["Installs"] = (
    df["Installs"]
    .astype(str)
    .str.replace(",", "", regex=False)
    .str.replace("+", "", regex=False)
)

df["Installs"] = pd.to_numeric(
    df["Installs"],
    errors="coerce"
)

# Convert Price to numeric
df["Price"] = (
    df["Price"]
    .astype(str)
    .str.replace("$", "", regex=False)
    .str.replace(",", "", regex=False)
)

df["Price"] = pd.to_numeric(
    df["Price"],
    errors="coerce"
)

# Convert Size to MB
def convert_size(value):
    value = str(value).strip()

    if value in ["nan", "NaN", "Varies with device", ""]:
        return np.nan

    try:
        if value.endswith("M"):
            return float(value[:-1])

        elif value.endswith("k"):
            return float(value[:-1]) / 1024

        elif value.endswith("G"):
            return float(value[:-1]) * 1024

        else:
            return float(value)

    except ValueError:
        return np.nan


df["Size_MB"] = df["Size"].apply(convert_size)

# Clean Type column
df["Type"] = df["Type"].astype("string").str.strip()

# Keep valid free and paid application records
df = df[df["Type"].isin(["Free", "Paid"])].copy()

# Fill missing content ratings
df["Content Rating"] = df["Content Rating"].fillna("Unknown")

# Fill missing genres
df["Genres"] = df["Genres"].fillna("Unknown")

# Remove rows with missing values needed for analysis
df = df.dropna(
    subset=["Rating", "Reviews", "Installs", "Price"]
).copy()

# Remove impossible negative values
df = df[
    (df["Reviews"] >= 0) &
    (df["Installs"] >= 0) &
    (df["Price"] >= 0)
].copy()

print("Data cleaning completed!")
print("Cleaned dataset shape:", df.shape)

print("\nMissing values after cleaning:")
print(df.isnull().sum())

# Save cleaned dataset
df.to_csv(
    "data/cleaned_googleplaystore.csv",
    index=False
)

# --------------------------------------------------
# STEP 4: BASIC STATISTICAL ANALYSIS
# --------------------------------------------------

print("\nSTEP 4: BASIC STATISTICAL ANALYSIS")

print("\nRating statistics:")
print(df["Rating"].describe())

print("\nReviews statistics:")
print(df["Reviews"].describe())

print("\nInstalls statistics:")
print(df["Installs"].describe())

print("\nPrice statistics:")
print(df["Price"].describe())

print("\nTotal applications:", len(df))
print("Average app rating:", round(df["Rating"].mean(), 2))
print("Total installations:", int(df["Installs"].sum()))

# --------------------------------------------------
# STEP 5: MOST POPULAR APP CATEGORIES
# --------------------------------------------------

print("\nSTEP 5: APP CATEGORY ANALYSIS")

category_counts = (
    df["Category"]
    .value_counts()
    .head(10)
)

print("\nTop 10 categories by number of applications:")
print(category_counts)

plt.figure(figsize=(12, 6))

sns.barplot(
    x=category_counts.values,
    y=category_counts.index
)

plt.title("Top 10 Google Play Store App Categories")
plt.xlabel("Number of Applications")
plt.ylabel("Category")
plt.tight_layout()

plt.savefig("charts/top_app_categories.png")
plt.close()

# --------------------------------------------------
# STEP 6: CATEGORY-WISE RATINGS
# --------------------------------------------------

print("\nSTEP 6: CATEGORY-WISE RATINGS")

category_rating = (
    df.groupby("Category")["Rating"]
    .agg(["mean", "count"])
    .sort_values("mean", ascending=False)
)

# Avoid highlighting categories with very few apps
reliable_categories = category_rating[
    category_rating["count"] >= 20
]

top_rated_categories = reliable_categories.head(10)

print("\nTop rated categories with at least 20 apps:")
print(top_rated_categories)

plt.figure(figsize=(12, 6))

sns.barplot(
    x=top_rated_categories["mean"],
    y=top_rated_categories.index
)

plt.title("Top 10 App Categories by Average Rating")
plt.xlabel("Average Rating")
plt.ylabel("Category")
plt.xlim(0, 5)

plt.tight_layout()
plt.savefig("charts/category_ratings.png")
plt.close()

# --------------------------------------------------
# STEP 7: FREE VS PAID APPLICATIONS
# --------------------------------------------------

print("\nSTEP 7: FREE VS PAID APPLICATION ANALYSIS")

type_counts = df["Type"].value_counts()

print("\nApplication type distribution:")
print(type_counts)

plt.figure(figsize=(7, 5))

plt.pie(
    type_counts.values,
    labels=type_counts.index,
    autopct="%1.1f%%",
    startangle=90
)

plt.title("Free vs Paid Applications")
plt.tight_layout()

plt.savefig("charts/free_vs_paid.png")
plt.close()

# Compare average ratings
type_ratings = df.groupby("Type")["Rating"].mean()

print("\nAverage rating by application type:")
print(type_ratings)

# --------------------------------------------------
# STEP 8: INSTALLATION ANALYSIS
# --------------------------------------------------

print("\nSTEP 8: INSTALLATION ANALYSIS")

category_installs = (
    df.groupby("Category")["Installs"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

print("\nTop 10 categories by total installations:")
print(category_installs)

plt.figure(figsize=(12, 6))

sns.barplot(
    x=category_installs.values,
    y=category_installs.index
)

plt.title("Top 10 Categories by Total Installations")
plt.xlabel("Total Installations")
plt.ylabel("Category")

plt.tight_layout()
plt.savefig("charts/category_installations.png")
plt.close()

# --------------------------------------------------
# STEP 9: APP RATING DISTRIBUTION
# --------------------------------------------------

print("\nSTEP 9: APP RATING DISTRIBUTION")

plt.figure(figsize=(9, 5))

sns.histplot(
    df["Rating"],
    bins=20,
    kde=True
)

plt.title("Distribution of Google Play Store App Ratings")
plt.xlabel("Rating")
plt.ylabel("Number of Applications")

plt.tight_layout()
plt.savefig("charts/rating_distribution.png")
plt.close()

# --------------------------------------------------
# STEP 10: APP PRICE ANALYSIS
# --------------------------------------------------

print("\nSTEP 10: APP PRICE ANALYSIS")

paid_apps = df[df["Type"] == "Paid"].copy()

print("Number of paid applications:", len(paid_apps))

if not paid_apps.empty:
    print("\nMost expensive applications:")
    print(
        paid_apps[
            ["App", "Category", "Price", "Rating"]
        ]
        .sort_values("Price", ascending=False)
        .head(10)
    )

    # Limit the chart to the 95th percentile
    price_limit = paid_apps["Price"].quantile(0.95)

    price_data = paid_apps[
        paid_apps["Price"] <= price_limit
    ]

    plt.figure(figsize=(9, 5))

    sns.histplot(
        price_data["Price"],
        bins=30,
        kde=True
    )

    plt.title("Paid App Price Distribution (Up to 95th Percentile)")
    plt.xlabel("Price in USD")
    plt.ylabel("Number of Applications")

    plt.tight_layout()
    plt.savefig("charts/paid_app_price_distribution.png")
    plt.close()

# --------------------------------------------------
# STEP 11: CONTENT RATING ANALYSIS
# --------------------------------------------------

print("\nSTEP 11: CONTENT RATING ANALYSIS")

content_counts = df["Content Rating"].value_counts()

print("\nContent rating distribution:")
print(content_counts)

plt.figure(figsize=(9, 5))

sns.barplot(
    x=content_counts.values,
    y=content_counts.index
)

plt.title("Applications by Content Rating")
plt.xlabel("Number of Applications")
plt.ylabel("Content Rating")

plt.tight_layout()
plt.savefig("charts/content_rating_distribution.png")
plt.close()

# --------------------------------------------------
# STEP 12: SAVE SUMMARY FILES
# --------------------------------------------------

print("\nSTEP 12: SAVING ANALYSIS RESULTS")

category_summary = (
    df.groupby("Category")
    .agg(
        Total_Apps=("App", "count"),
        Average_Rating=("Rating", "mean"),
        Total_Reviews=("Reviews", "sum"),
        Total_Installs=("Installs", "sum"),
        Average_Price=("Price", "mean")
    )
    .sort_values("Total_Installs", ascending=False)
)

category_summary.to_csv("category_summary.csv")

type_summary = (
    df.groupby("Type")
    .agg(
        Total_Apps=("App", "count"),
        Average_Rating=("Rating", "mean"),
        Average_Price=("Price", "mean"),
        Total_Installs=("Installs", "sum")
    )
)

type_summary.to_csv("app_type_summary.csv")

# Save top 10 apps by installation count
top_apps = (
    df.sort_values("Installs", ascending=False)
    [["App", "Category", "Rating", "Installs", "Type", "Price"]]
    .head(10)
)

top_apps.to_csv("top_10_apps.csv", index=False)

print("Summary files saved successfully!")

# --------------------------------------------------
# STEP 13: KEY BUSINESS INSIGHTS
# --------------------------------------------------

print("\nSTEP 13: KEY BUSINESS INSIGHTS")

print("\n1. Most common app category:")
print(category_counts.index[0])

print("\n2. Highest average rating category with at least 20 apps:")
print(reliable_categories["mean"].idxmax())

print("\n3. Most installed app category:")
print(category_installs.index[0])

print("\n4. Most common application type:")
print(type_counts.index[0])

print("\n5. Average app rating:")
print(round(df["Rating"].mean(), 2))

print("\n6. Average paid app price:")
if not paid_apps.empty:
    print(round(paid_apps["Price"].mean(), 2), "USD")
else:
    print("No paid applications available.")

# --------------------------------------------------
# STEP 14: FINAL SUMMARY
# --------------------------------------------------

print("\n" + "=" * 60)
print("GOOGLE PLAY STORE ANALYSIS COMPLETED!")
print("=" * 60)

print("\nFinal dataset shape:", df.shape)

print("\nGenerated charts:")
print("- top_app_categories.png")
print("- category_ratings.png")
print("- free_vs_paid.png")
print("- category_installations.png")
print("- rating_distribution.png")
print("- paid_app_price_distribution.png")
print("- content_rating_distribution.png")

print("\nGenerated CSV files:")
print("- cleaned_googleplaystore.csv")
print("- category_summary.csv")
print("- app_type_summary.csv")
print("- top_10_apps.csv")

print("\nAll analysis steps completed successfully!")
