
import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.model_selection import train_test_split
from sklearn.impute import SimpleImputer
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

# ============================================================
# HOUSE PRICE PREDICTION PROJECT
# ============================================================

DATA_PATH = os.path.join("data", "AmesHousing.csv")
CHART_DIR = "charts"

os.makedirs(CHART_DIR, exist_ok=True)

print("=" * 60)
print("HOUSE PRICE PREDICTION PROJECT")
print("=" * 60)

# STEP 1: LOAD DATASET

print("\nSTEP 1: LOADING DATASET")

df = pd.read_csv(DATA_PATH)

df.columns = df.columns.astype(str).str.strip().str.lower()

print("Dataset loaded successfully!")
print("Dataset shape:", df.shape)
print("\nFirst five records:")
print(df.head())

# STEP 2: DATA CLEANING

print("\nSTEP 2: DATA CLEANING")

target_column = "saleprice"

if target_column not in df.columns:
    raise ValueError("SalePrice column not found in dataset.")

df[target_column] = pd.to_numeric(
    df[target_column], errors="coerce"
)

df = df.dropna(subset=[target_column])
df = df[df[target_column] > 0].copy()

print("Rows after removing invalid sale prices:", len(df))
print("Missing values in target:", df[target_column].isnull().sum())

# STEP 3: SELECT FEATURES

print("\nSTEP 3: FEATURE SELECTION")

possible_features = [
    "overall_qual",
    "gr_liv_area",
    "garage_cars",
    "total_bsmt_sf",
    "year_built",
    "full_bath",
    "bedroom_abvgr",
    "1st_flr_sf",
    "lot_area"
]

features = [
    col for col in possible_features
    if col in df.columns
]

if len(features) < 3:
    raise ValueError(
        "Not enough numeric features found. Check dataset columns."
    )

X = df[features].apply(pd.to_numeric, errors="coerce")
y = df[target_column]

print("Selected features:")
print(features)

print("\nMissing values in selected features:")
print(X.isnull().sum())

# STEP 4: TRAIN-TEST SPLIT

print("\nSTEP 4: SPLITTING DATA")

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

print("Training records:", len(X_train))
print("Testing records:", len(X_test))

# STEP 5: BUILD AND TRAIN MODEL

print("\nSTEP 5: TRAINING LINEAR REGRESSION MODEL")

model = Pipeline([
    ("imputer", SimpleImputer(strategy="median")),
    ("regressor", LinearRegression())
])

model.fit(X_train, y_train)

print("Model training completed successfully!")

# STEP 6: MAKE PREDICTIONS

print("\nSTEP 6: MAKING PREDICTIONS")

predictions = model.predict(X_test)

print("Predictions generated successfully!")

# STEP 7: MODEL EVALUATION

print("\nSTEP 7: MODEL EVALUATION")

mae = mean_absolute_error(y_test, predictions)

rmse = np.sqrt(
    mean_squared_error(y_test, predictions)
)

r2 = r2_score(y_test, predictions)

print("\nMODEL PERFORMANCE")
print("-" * 40)
print(f"Mean Absolute Error (MAE): ${mae:,.2f}")
print(f"Root Mean Squared Error (RMSE): ${rmse:,.2f}")
print(f"R-squared Score: {r2:.4f}")
print("-" * 40)

# STEP 8: SAVE PREDICTIONS

print("\nSTEP 8: SAVING PREDICTIONS")

results = pd.DataFrame({
    "Actual Price": y_test.values,
    "Predicted Price": predictions
})

results.to_csv(
    "house_price_predictions.csv",
    index=False
)

print("Predictions saved successfully!")

# STEP 9: SAVE MODEL METRICS

metrics = pd.DataFrame({
    "Metric": ["MAE", "RMSE", "R2 Score"],
    "Value": [mae, rmse, r2]
})

metrics.to_csv("model_metrics.csv", index=False)

print("Model metrics saved successfully!")

# STEP 10: ACTUAL VS PREDICTED CHART

print("\nSTEP 9: CREATING CHARTS")

plt.figure(figsize=(8, 6))

sns.scatterplot(
    x=y_test.values,
    y=predictions
)

plt.plot(
    [y_test.min(), y_test.max()],
    [y_test.min(), y_test.max()],
    linestyle="--"
)

plt.xlabel("Actual House Price")
plt.ylabel("Predicted House Price")
plt.title("Actual vs Predicted House Prices")

plt.tight_layout()

plt.savefig(
    os.path.join(CHART_DIR, "actual_vs_predicted.png")
)

plt.close()

# STEP 11: RESIDUAL DISTRIBUTION

residuals = y_test.values - predictions

plt.figure(figsize=(8, 6))

sns.histplot(
    residuals,
    kde=True
)

plt.xlabel("Prediction Error")
plt.ylabel("Frequency")
plt.title("Distribution of Prediction Errors")

plt.tight_layout()

plt.savefig(
    os.path.join(CHART_DIR, "residual_distribution.png")
)

plt.close()

# STEP 12: FEATURE CORRELATION HEATMAP

correlation_data = df[features + [target_column]].corr()

plt.figure(figsize=(11, 8))

sns.heatmap(
    correlation_data,
    annot=True,
    cmap="coolwarm",
    fmt=".2f"
)

plt.title("Feature Correlation Heatmap")

plt.tight_layout()

plt.savefig(
    os.path.join(CHART_DIR, "feature_correlation.png")
)

plt.close()

# STEP 13: FEATURE IMPORTANCE

coefficients = model.named_steps["regressor"].coef_

feature_importance = pd.DataFrame({
    "Feature": features,
    "Coefficient": coefficients
})

feature_importance["Absolute Importance"] = (
    feature_importance["Coefficient"].abs()
)

feature_importance = feature_importance.sort_values(
    by="Absolute Importance",
    ascending=False
)

feature_importance.to_csv(
    "feature_importance.csv",
    index=False
)

plt.figure(figsize=(10, 6))

sns.barplot(
    data=feature_importance,
    x="Coefficient",
    y="Feature"
)

plt.title("Linear Regression Feature Coefficients")
plt.xlabel("Coefficient")
plt.ylabel("Feature")

plt.tight_layout()

plt.savefig(
    os.path.join(CHART_DIR, "feature_importance.png")
)

plt.close()

# STEP 14: FINAL OUTPUT

print("\nSTEP 10: ALL OUTPUTS SAVED")

print("\nGenerated files:")
print("1. house_price_predictions.csv")
print("2. model_metrics.csv")
print("3. feature_importance.csv")
print("4. charts/actual_vs_predicted.png")
print("5. charts/residual_distribution.png")
print("6. charts/feature_correlation.png")
print("7. charts/feature_importance.png")

print("\n" + "=" * 60)
print("HOUSE PRICE PREDICTION ANALYSIS COMPLETED!")
print("=" * 60)
