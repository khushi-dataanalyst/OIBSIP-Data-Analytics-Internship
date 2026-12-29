
# ============================================================
# OIBSIP TASK 2: CUSTOMER SEGMENTATION ANALYSIS
# Techniques: RFM Analysis and K-Means Clustering
# ============================================================

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

from pathlib import Path
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score

# ------------------------------------------------------------
# 1. PROJECT PATHS
# ------------------------------------------------------------

BASE_DIR = Path(__file__).resolve().parent
DATA_PATH = BASE_DIR / "data" / "Online Retail.xlsx"
CHARTS_DIR = BASE_DIR / "charts"

CHARTS_DIR.mkdir(exist_ok=True)

sns.set_theme(style="whitegrid")

print("\n" + "=" * 60)
print("CUSTOMER SEGMENTATION ANALYSIS")
print("=" * 60)

# ------------------------------------------------------------
# 2. LOAD DATASET
# ------------------------------------------------------------

print("\nSTEP 1: LOADING DATASET")

if not DATA_PATH.exists():
    raise FileNotFoundError(
        f"Dataset not found at: {DATA_PATH}\n"
        "Please place Online Retail.xlsx inside the data folder."
    )

df = pd.read_excel(DATA_PATH)

print("Dataset loaded successfully!")
print("Rows and columns:", df.shape)

print("\nFirst five records:")
print(df.head())

print("\nColumn information:")
print(df.info())

# ------------------------------------------------------------
# 3. DATA QUALITY CHECK
# ------------------------------------------------------------

print("\nSTEP 2: DATA QUALITY CHECK")

print("\nMissing values:")
print(df.isnull().sum())

print("\nDuplicate records:", df.duplicated().sum())

print("\nOriginal number of records:", len(df))

# ------------------------------------------------------------
# 4. DATA CLEANING
# ------------------------------------------------------------

print("\nSTEP 3: DATA CLEANING")

original_rows = len(df)

# Remove duplicate rows
df = df.drop_duplicates()

# Convert required columns into correct data types
df["InvoiceDate"] = pd.to_datetime(
    df["InvoiceDate"],
    errors="coerce"
)

df["CustomerID"] = pd.to_numeric(
    df["CustomerID"],
    errors="coerce"
)

# Remove records without customer ID or valid invoice date
df = df.dropna(subset=["CustomerID", "InvoiceDate"])

# Remove cancelled invoices
df = df[
    ~df["InvoiceNo"].astype(str).str.startswith("C")
]

# Remove invalid quantities and prices
df = df[
    (df["Quantity"] > 0) &
    (df["UnitPrice"] > 0)
]

# Convert customer ID into integer
df["CustomerID"] = df["CustomerID"].astype(int)

# Calculate total purchase amount
df["TotalAmount"] = df["Quantity"] * df["UnitPrice"]

cleaned_rows = len(df)

print("Original records:", original_rows)
print("Cleaned records:", cleaned_rows)
print("Removed records:", original_rows - cleaned_rows)

print("\nCleaned dataset:")
print(df.head())

df.to_csv(
    BASE_DIR / "cleaned_online_retail.csv",
    index=False
)

# ------------------------------------------------------------
# 5. RFM ANALYSIS
# ------------------------------------------------------------

print("\nSTEP 4: RFM ANALYSIS")

# Recency reference date: one day after latest invoice
reference_date = df["InvoiceDate"].max() + pd.Timedelta(days=1)

# Calculate Recency, Frequency and Monetary value
rfm = df.groupby("CustomerID").agg(
    Recency=("InvoiceDate", lambda dates:
             (reference_date - dates.max()).days),

    Frequency=("InvoiceNo", "nunique"),

    Monetary=("TotalAmount", "sum")
)

print("\nRFM Analysis:")
print(rfm.head())

print("\nRFM Statistics:")
print(rfm.describe())

rfm.to_csv(BASE_DIR / "rfm_analysis.csv")

# ------------------------------------------------------------
# 6. RFM DISTRIBUTION CHARTS
# ------------------------------------------------------------

print("\nSTEP 5: CREATING RFM CHARTS")

fig, axes = plt.subplots(1, 3, figsize=(16, 5))

sns.histplot(
    rfm["Recency"],
    bins=30,
    kde=True,
    ax=axes[0]
)
axes[0].set_title("Customer Recency")

sns.histplot(
    rfm["Frequency"],
    bins=30,
    kde=True,
    ax=axes[1]
)
axes[1].set_title("Customer Frequency")

sns.histplot(
    rfm["Monetary"],
    bins=30,
    kde=True,
    ax=axes[2]
)
axes[2].set_title("Customer Monetary Value")

plt.tight_layout()
plt.savefig(CHARTS_DIR / "rfm_distribution.png")
plt.close()

# ------------------------------------------------------------
# 7. PREPARE DATA FOR K-MEANS
# ------------------------------------------------------------

print("\nSTEP 6: PREPARING DATA FOR K-MEANS")

# Log transformation reduces skewness in RFM values
rfm_log = np.log1p(
    rfm[["Recency", "Frequency", "Monetary"]]
)

# Standardize the values
scaler = StandardScaler()

rfm_scaled = scaler.fit_transform(rfm_log)

print("RFM data standardized successfully.")

# ------------------------------------------------------------
# 8. ELBOW METHOD
# ------------------------------------------------------------

print("\nSTEP 7: ELBOW METHOD")

inertia_values = []
k_values = range(2, 9)

for k in k_values:

    model = KMeans(
        n_clusters=k,
        random_state=42,
        n_init=10
    )

    model.fit(rfm_scaled)

    inertia_values.append(model.inertia_)

plt.figure(figsize=(9, 5))

plt.plot(
    list(k_values),
    inertia_values,
    marker="o"
)

plt.title("Elbow Method")
plt.xlabel("Number of Clusters (K)")
plt.ylabel("Inertia")
plt.xticks(list(k_values))
plt.tight_layout()

plt.savefig(CHARTS_DIR / "elbow_method.png")
plt.close()

print("Elbow method chart saved.")

# ------------------------------------------------------------
# 9. K-MEANS CLUSTERING
# ------------------------------------------------------------

print("\nSTEP 8: APPLYING K-MEANS CLUSTERING")

# Initial choice of four clusters.
# We will review the elbow chart before finalizing K.

optimal_k = 4

kmeans = KMeans(
    n_clusters=optimal_k,
    random_state=42,
    n_init=10
)

rfm["Cluster"] = kmeans.fit_predict(rfm_scaled)

score = silhouette_score(
    rfm_scaled,
    rfm["Cluster"]
)

print("Number of clusters:", optimal_k)
print("Silhouette score:", round(score, 4))

# ------------------------------------------------------------
# 10. CUSTOMER SEGMENT PROFILES
# ------------------------------------------------------------

print("\nSTEP 9: CUSTOMER SEGMENTATION")

cluster_summary = rfm.groupby("Cluster").agg(
    Customers=("Recency", "count"),
    Average_Recency=("Recency", "mean"),
    Average_Frequency=("Frequency", "mean"),
    Average_Monetary=("Monetary", "mean")
)

# Create a relative ranking based on the RFM values.
# This gives an initial segment label; we will verify it
# against the actual cluster profiles.

cluster_summary["ValueScore"] = (
    cluster_summary["Average_Frequency"].rank(pct=True)
    + cluster_summary["Average_Monetary"].rank(pct=True)
    + (1 - cluster_summary["Average_Recency"].rank(pct=True))
)

ranked_clusters = cluster_summary[
    "ValueScore"
].sort_values(ascending=False).index.tolist()

segment_names = [
    "High Value Customers",
    "Loyal Customers",
    "Potential Customers",
    "At Risk Customers"
]

segment_mapping = {
    cluster: segment_names[index]
    for index, cluster in enumerate(ranked_clusters)
}

rfm["Segment"] = rfm["Cluster"].map(segment_mapping)

print("\nCluster summary:")
print(cluster_summary.round(2))

print("\nCustomer counts by segment:")
print(rfm["Segment"].value_counts())

# ------------------------------------------------------------
# 11. CUSTOMER SEGMENT CHART
# ------------------------------------------------------------

print("\nSTEP 10: CREATING SEGMENT CHARTS")

plt.figure(figsize=(10, 6))

sns.countplot(
    data=rfm,
    x="Segment",
    hue="Segment",
    order=rfm["Segment"].value_counts().index,
    legend=False
)

plt.title("Customer Distribution by Segment")
plt.xlabel("Customer Segment")
plt.ylabel("Number of Customers")
plt.xticks(rotation=20)
plt.tight_layout()

plt.savefig(CHARTS_DIR / "customer_segments.png")
plt.close()

# ------------------------------------------------------------
# 12. CLUSTER SCATTER PLOT
# ------------------------------------------------------------

plt.figure(figsize=(10, 6))

sns.scatterplot(
    data=rfm,
    x="Recency",
    y="Monetary",
    hue="Segment",
    alpha=0.7
)

plt.title("Customer Segmentation: Recency vs Monetary")
plt.xlabel("Recency (Days)")
plt.ylabel("Monetary Value")
plt.tight_layout()

plt.savefig(CHARTS_DIR / "customer_cluster_scatter.png")
plt.close()

# ------------------------------------------------------------
# 13. SAVE FINAL RESULTS
# ------------------------------------------------------------

print("\nSTEP 11: SAVING RESULTS")

rfm.to_csv(
    BASE_DIR / "customer_segments.csv"
)

cluster_summary.to_csv(
    BASE_DIR / "cluster_summary.csv"
)

print("RFM analysis saved.")
print("Customer segments saved.")
print("Cluster summary saved.")

# ------------------------------------------------------------
# 14. BUSINESS RECOMMENDATIONS
# ------------------------------------------------------------

print("\n" + "=" * 60)
print("BUSINESS RECOMMENDATIONS")
print("=" * 60)

print("""
1. HIGH VALUE CUSTOMERS
   Offer exclusive rewards, premium services and loyalty benefits.

2. LOYAL CUSTOMERS
   Encourage repeat purchases through membership programmes.

3. POTENTIAL CUSTOMERS
   Provide personalized offers to increase purchase frequency.

4. AT RISK CUSTOMERS
   Use re-engagement campaigns and special discounts.

Note: These segment labels are initial interpretations based
on relative RFM profiles. Review the cluster summary before
using them for actual business decisions.
""")

print("\n" + "=" * 60)
print("CUSTOMER SEGMENTATION ANALYSIS COMPLETED!")
print("=" * 60)

print("\nCheck the charts folder for all generated graphs.")
