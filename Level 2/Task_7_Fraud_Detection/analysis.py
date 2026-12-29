
import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (
    classification_report,
    confusion_matrix,
    precision_score,
    recall_score,
    f1_score,
    roc_auc_score,
    average_precision_score,
    precision_recall_curve,
    roc_curve
)

# --------------------------------------------------
# STEP 1: CREATE FOLDERS AND LOAD DATASET
# --------------------------------------------------

os.makedirs("charts", exist_ok=True)
os.makedirs("data", exist_ok=True)

print("=" * 60)
print("CREDIT CARD FRAUD DETECTION PROJECT")
print("=" * 60)

print("\nSTEP 1: LOADING DATASET")

df = pd.read_csv("data/creditcard.csv")

print("Dataset loaded successfully!")
print("Dataset shape:", df.shape)

print("\nFirst five records:")
print(df.head())

# --------------------------------------------------
# STEP 2: UNDERSTAND THE DATA
# --------------------------------------------------

print("\nSTEP 2: DATASET INFORMATION")

print("\nColumn names:")
print(df.columns.tolist())

print("\nDataset information:")
df.info()

print("\nMissing values:")
print(df.isnull().sum().sum())

print("\nDuplicate records:", df.duplicated().sum())

print("\nTransaction class distribution:")
print(df["Class"].value_counts())

print("\nTransaction percentages:")
print(df["Class"].value_counts(normalize=True) * 100)

# --------------------------------------------------
# STEP 3: DATA CLEANING
# --------------------------------------------------

print("\nSTEP 3: DATA CLEANING")

df = df.drop_duplicates().copy()

print("Shape after removing duplicates:", df.shape)

# --------------------------------------------------
# STEP 4: EXPLORATORY DATA ANALYSIS
# --------------------------------------------------

print("\nSTEP 4: EXPLORATORY DATA ANALYSIS")

class_counts = df["Class"].value_counts().sort_index()

plt.figure(figsize=(8, 5))
sns.barplot(
    x=["Genuine", "Fraud"],
    y=[class_counts.get(0, 0), class_counts.get(1, 0)]
)
plt.yscale("log")
plt.title("Genuine vs Fraudulent Transactions")
plt.xlabel("Transaction Type")
plt.ylabel("Number of Transactions (Log Scale)")
plt.tight_layout()
plt.savefig("charts/class_distribution.png")
plt.close()

print("Class distribution chart saved.")

# Transaction amount distribution

plt.figure(figsize=(8, 5))
sns.histplot(
    data=df,
    x="Amount",
    hue="Class",
    bins=50,
    element="step",
    stat="density",
    common_norm=False
)
plt.title("Transaction Amount Distribution")
plt.xlabel("Transaction Amount")
plt.ylabel("Density")
plt.tight_layout()
plt.savefig("charts/transaction_amount_distribution.png")
plt.close()

print("Transaction amount chart saved.")

# --------------------------------------------------
# STEP 5: PREPARE DATA FOR MODEL
# --------------------------------------------------

print("\nSTEP 5: PREPARING DATA")

X = df.drop("Class", axis=1)
y = df["Class"]

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

print("Training records:", X_train.shape[0])
print("Testing records:", X_test.shape[0])

print("\nTraining class distribution:")
print(y_train.value_counts())

# --------------------------------------------------
# STEP 6: TRAIN RANDOM FOREST MODEL
# --------------------------------------------------

print("\nSTEP 6: TRAINING RANDOM FOREST MODEL")

model = RandomForestClassifier(
    n_estimators=100,
    class_weight="balanced_subsample",
    random_state=42,
    n_jobs=-1
)

model.fit(X_train, y_train)

print("Model training completed!")

# --------------------------------------------------
# STEP 7: MAKE PREDICTIONS
# --------------------------------------------------

print("\nSTEP 7: MAKING PREDICTIONS")

y_pred = model.predict(X_test)
y_prob = model.predict_proba(X_test)[:, 1]

print("Predictions completed!")

# --------------------------------------------------
# STEP 8: MODEL EVALUATION
# --------------------------------------------------

print("\nSTEP 8: MODEL EVALUATION")

precision = precision_score(y_test, y_pred, zero_division=0)
recall = recall_score(y_test, y_pred, zero_division=0)
f1 = f1_score(y_test, y_pred, zero_division=0)
roc_auc = roc_auc_score(y_test, y_prob)
pr_auc = average_precision_score(y_test, y_prob)

print("\nClassification Report:")
print(classification_report(
    y_test,
    y_pred,
    target_names=["Genuine", "Fraud"],
    zero_division=0
))

print("\nModel Performance:")
print("Precision:", round(precision, 4))
print("Recall:", round(recall, 4))
print("F1 Score:", round(f1, 4))
print("ROC-AUC:", round(roc_auc, 4))
print("PR-AUC (Average Precision):", round(pr_auc, 4))

metrics = pd.DataFrame({
    "Metric": [
        "Precision",
        "Recall",
        "F1 Score",
        "ROC-AUC",
        "PR-AUC"
    ],
    "Value": [
        precision,
        recall,
        f1,
        roc_auc,
        pr_auc
    ]
})

metrics.to_csv("model_metrics.csv", index=False)

# --------------------------------------------------
# STEP 9: CONFUSION MATRIX
# --------------------------------------------------

print("\nSTEP 9: CONFUSION MATRIX")

cm = confusion_matrix(y_test, y_pred)

plt.figure(figsize=(7, 5))
sns.heatmap(
    cm,
    annot=True,
    fmt="d",
    cmap="Blues",
    xticklabels=["Genuine", "Fraud"],
    yticklabels=["Genuine", "Fraud"]
)
plt.title("Fraud Detection Confusion Matrix")
plt.xlabel("Predicted Class")
plt.ylabel("Actual Class")
plt.tight_layout()
plt.savefig("charts/confusion_matrix.png")
plt.close()

print("Confusion matrix chart saved.")

# --------------------------------------------------
# STEP 10: PRECISION-RECALL CURVE
# --------------------------------------------------

print("\nSTEP 10: PRECISION-RECALL CURVE")

pr_precision, pr_recall, _ = precision_recall_curve(
    y_test,
    y_prob
)

plt.figure(figsize=(8, 5))
plt.plot(pr_recall, pr_precision)
plt.xlabel("Recall")
plt.ylabel("Precision")
plt.title("Precision-Recall Curve")
plt.tight_layout()
plt.savefig("charts/precision_recall_curve.png")
plt.close()

print("Precision-recall curve saved.")

# --------------------------------------------------
# STEP 11: ROC CURVE
# --------------------------------------------------

print("\nSTEP 11: ROC CURVE")

fpr, tpr, _ = roc_curve(y_test, y_prob)

plt.figure(figsize=(8, 5))
plt.plot(fpr, tpr, label=f"ROC-AUC = {roc_auc:.4f}")
plt.plot([0, 1], [0, 1], linestyle="--")
plt.xlabel("False Positive Rate")
plt.ylabel("True Positive Rate")
plt.title("ROC Curve")
plt.legend()
plt.tight_layout()
plt.savefig("charts/roc_curve.png")
plt.close()

print("ROC curve saved.")

# --------------------------------------------------
# STEP 12: FEATURE IMPORTANCE
# --------------------------------------------------

print("\nSTEP 12: FEATURE IMPORTANCE")

importance = pd.DataFrame({
    "Feature": X.columns,
    "Importance": model.feature_importances_
})

importance = importance.sort_values(
    by="Importance",
    ascending=False
)

importance.to_csv("feature_importance.csv", index=False)

plt.figure(figsize=(10, 7))
sns.barplot(
    data=importance.head(15),
    x="Importance",
    y="Feature"
)
plt.title("Top 15 Important Features")
plt.tight_layout()
plt.savefig("charts/feature_importance.png")
plt.close()

print("Feature importance chart saved.")

# --------------------------------------------------
# STEP 13: SAVE PREDICTIONS
# --------------------------------------------------

print("\nSTEP 13: SAVING PREDICTIONS")

predictions = X_test.copy()
predictions["Actual_Class"] = y_test.values
predictions["Predicted_Class"] = y_pred
predictions["Fraud_Probability"] = y_prob

predictions.to_csv(
    "fraud_detection_predictions.csv",
    index=False
)

print("Predictions saved successfully!")

# --------------------------------------------------
# STEP 14: FINAL SUMMARY
# --------------------------------------------------

print("\n" + "=" * 60)
print("FRAUD DETECTION PROJECT COMPLETED!")
print("=" * 60)

print("\nFinal Dataset Shape:", df.shape)
print("Total Genuine Transactions:", int((df["Class"] == 0).sum()))
print("Total Fraudulent Transactions:", int((df["Class"] == 1).sum()))

print("\nGenerated Files:")
print("- model_metrics.csv")
print("- feature_importance.csv")
print("- fraud_detection_predictions.csv")
print("- charts/class_distribution.png")
print("- charts/transaction_amount_distribution.png")
print("- charts/confusion_matrix.png")
print("- charts/precision_recall_curve.png")
print("- charts/roc_curve.png")
print("- charts/feature_importance.png")

print("\nRemember: Fraud detection is an imbalanced classification problem.")
print("Accuracy alone is not sufficient to evaluate this model.")
