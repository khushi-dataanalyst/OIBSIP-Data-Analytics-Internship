
import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix
)

# =====================================================
# WINE QUALITY PREDICTION PROJECT
# =====================================================

DATA_DIR = "data"
CHART_DIR = "charts"

os.makedirs(CHART_DIR, exist_ok=True)

print("=" * 60)
print("WINE QUALITY PREDICTION PROJECT")
print("=" * 60)

# STEP 1: LOAD DATASETS

print("\nSTEP 1: LOADING DATASETS")

red = pd.read_csv(
    os.path.join(DATA_DIR, "winequality-red.csv"),
    sep=";"
)

white = pd.read_csv(
    os.path.join(DATA_DIR, "winequality-white.csv"),
    sep=";"
)

red["wine_type"] = "Red"
white["wine_type"] = "White"

df = pd.concat([red, white], ignore_index=True)

print("Datasets loaded successfully!")
print("Combined dataset shape:", df.shape)
print("\nFirst five records:")
print(df.head())

# STEP 2: DATA CLEANING

print("\nSTEP 2: DATA CLEANING")

print("Missing values:")
print(df.isnull().sum().sum())

print("Duplicate records:", df.duplicated().sum())

df = df.drop_duplicates().copy()

print("Shape after removing duplicates:", df.shape)

# STEP 3: EXPLORATORY DATA ANALYSIS

print("\nSTEP 3: EXPLORATORY DATA ANALYSIS")

print("\nDataset information:")
print(df.info())

print("\nStatistical summary:")
print(df.describe())

print("\nWine quality distribution:")
print(df["quality"].value_counts().sort_index())

# STEP 4: WINE QUALITY DISTRIBUTION

plt.figure(figsize=(8, 6))

sns.countplot(
    data=df,
    x="quality"
)

plt.title("Wine Quality Distribution")
plt.xlabel("Wine Quality")
plt.ylabel("Number of Wines")

plt.tight_layout()
plt.savefig(
    os.path.join(CHART_DIR, "wine_quality_distribution.png")
)
plt.close()

# STEP 5: RED VS WHITE WINE DISTRIBUTION

plt.figure(figsize=(7, 5))

sns.countplot(
    data=df,
    x="wine_type"
)

plt.title("Red vs White Wine Distribution")
plt.xlabel("Wine Type")
plt.ylabel("Number of Records")

plt.tight_layout()
plt.savefig(
    os.path.join(CHART_DIR, "wine_type_distribution.png")
)
plt.close()

# STEP 6: CORRELATION HEATMAP

plt.figure(figsize=(12, 8))

correlation = df.drop(columns=["wine_type"]).corr()

sns.heatmap(
    correlation,
    annot=True,
    cmap="coolwarm",
    fmt=".2f"
)

plt.title("Wine Features Correlation Heatmap")

plt.tight_layout()
plt.savefig(
    os.path.join(CHART_DIR, "correlation_heatmap.png")
)
plt.close()

# STEP 7: QUALITY BY WINE TYPE

plt.figure(figsize=(8, 6))

sns.boxplot(
    data=df,
    x="wine_type",
    y="quality"
)

plt.title("Wine Quality by Wine Type")
plt.xlabel("Wine Type")
plt.ylabel("Quality Score")

plt.tight_layout()
plt.savefig(
    os.path.join(CHART_DIR, "quality_by_wine_type.png")
)
plt.close()

# STEP 8: PREPARE DATA FOR MACHINE LEARNING

print("\nSTEP 4: PREPARING MACHINE LEARNING DATA")

# Convert quality into three categories:
# 0-5 = Low, 6 = Medium, 7-10 = High

df["quality_category"] = pd.cut(
    df["quality"],
    bins=[0, 5, 6, 10],
    labels=["Low", "Medium", "High"]
)

df = df.dropna(subset=["quality_category"]).copy()

X = df.drop(
    columns=["quality", "quality_category"]
)

X = pd.get_dummies(
    X,
    columns=["wine_type"],
    drop_first=True,
    dtype=int
)

y = df["quality_category"]

print("Features selected:", X.columns.tolist())
print("\nQuality categories:")
print(y.value_counts())

# STEP 9: TRAIN-TEST SPLIT

print("\nSTEP 5: SPLITTING DATA")

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

print("Training records:", len(X_train))
print("Testing records:", len(X_test))

# STEP 10: TRAIN RANDOM FOREST MODEL

print("\nSTEP 6: TRAINING RANDOM FOREST MODEL")

model = RandomForestClassifier(
    n_estimators=200,
    random_state=42,
    class_weight="balanced",
    n_jobs=-1
)

model.fit(X_train, y_train)

print("Model training completed successfully!")

# STEP 11: PREDICTIONS

print("\nSTEP 7: MAKING PREDICTIONS")

predictions = model.predict(X_test)

# STEP 12: MODEL EVALUATION

print("\nSTEP 8: MODEL EVALUATION")

accuracy = accuracy_score(y_test, predictions)

print(f"\nModel Accuracy: {accuracy * 100:.2f}%")

print("\nClassification Report:")
print(
    classification_report(
        y_test,
        predictions,
        zero_division=0
    )
)

# STEP 13: CONFUSION MATRIX

cm = confusion_matrix(
    y_test,
    predictions,
    labels=["Low", "Medium", "High"]
)

plt.figure(figsize=(7, 5))

sns.heatmap(
    cm,
    annot=True,
    fmt="d",
    cmap="Blues",
    xticklabels=["Low", "Medium", "High"],
    yticklabels=["Low", "Medium", "High"]
)

plt.title("Wine Quality Prediction - Confusion Matrix")
plt.xlabel("Predicted Quality")
plt.ylabel("Actual Quality")

plt.tight_layout()
plt.savefig(
    os.path.join(CHART_DIR, "confusion_matrix.png")
)
plt.close()

# STEP 14: FEATURE IMPORTANCE

importance = pd.DataFrame({
    "Feature": X.columns,
    "Importance": model.feature_importances_
})

importance = importance.sort_values(
    by="Importance",
    ascending=False
)

importance.to_csv(
    "feature_importance.csv",
    index=False
)

plt.figure(figsize=(10, 7))

sns.barplot(
    data=importance,
    x="Importance",
    y="Feature"
)

plt.title("Important Features for Wine Quality Prediction")
plt.xlabel("Importance")
plt.ylabel("Feature")

plt.tight_layout()
plt.savefig(
    os.path.join(CHART_DIR, "feature_importance.png")
)
plt.close()

# STEP 15: SAVE PREDICTIONS

results = pd.DataFrame({
    "Actual Quality": y_test.values,
    "Predicted Quality": predictions
})

results.to_csv(
    "wine_quality_predictions.csv",
    index=False
)

# STEP 16: SAVE MODEL METRICS

metrics = pd.DataFrame({
    "Metric": ["Accuracy"],
    "Value": [accuracy]
})

metrics.to_csv(
    "model_metrics.csv",
    index=False
)

print("\nSTEP 9: OUTPUT FILES SAVED")

print("1. wine_quality_predictions.csv")
print("2. feature_importance.csv")
print("3. model_metrics.csv")
print("4. Charts saved in charts folder")

print("\n" + "=" * 60)
print("WINE QUALITY PREDICTION COMPLETED!")
print("=" * 60)
