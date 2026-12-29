
# Credit Card Fraud Detection

## Project Overview
This project detects fraudulent credit card transactions using Machine Learning. A Random Forest Classifier is trained to distinguish between genuine and fraudulent transactions.

## Objectives
- Analyze credit card transaction data.
- Identify fraudulent transaction patterns.
- Handle highly imbalanced transaction data.
- Build a fraud detection classification model.
- Evaluate model performance using appropriate metrics.

## Dataset
Dataset: Credit Card Fraud Detection Dataset

Source: Kaggle – Credit Card Fraud Detection

Dataset details:
- Original records: 284,807
- Original columns: 31
- Genuine transactions: 284,315
- Fraudulent transactions: 492
- Missing values: 0
- Duplicate records removed: 1,081
- Final records: 283,726

### Important Columns
- Time: Seconds elapsed between the first transaction and the transaction.
- V1–V28: Anonymized transaction features.
- Amount: Transaction amount.
- Class: Target variable (0 = Genuine, 1 = Fraud).

## Technologies Used
- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- Random Forest Classifier

## Project Workflow
1. Load the credit card transaction dataset.
2. Explore the dataset and check missing values.
3. Remove duplicate records.
4. Analyze genuine and fraudulent transactions.
5. Separate input features and target variable.
6. Split the dataset into training and testing sets using stratification.
7. Train a Random Forest classification model.
8. Predict fraudulent transactions.
9. Evaluate model performance.
10. Generate charts and save prediction results.

## Model Performance

The Random Forest model achieved the following results:

| Evaluation Metric | Score |
|---|---:|
| Precision | 97.10% |
| Recall | 70.53% |
| F1 Score | 81.71% |
| ROC-AUC | 92.46% |
| PR-AUC | 79.63% |

## Visualizations
The following visualizations were generated:

1. Genuine vs Fraudulent Transaction Distribution
2. Transaction Amount Distribution
3. Confusion Matrix
4. Precision-Recall Curve
5. ROC Curve
6. Feature Importance

## Output Files
- `model_metrics.csv`
- `feature_importance.csv`
- `fraud_detection_predictions.csv`

## Project Structure

```text
Task_7_Fraud_Detection/
│
├── data/
│   └── creditcard.csv
│
├── charts/
│   ├── class_distribution.png
│   ├── transaction_amount_distribution.png
│   ├── confusion_matrix.png
│   ├── precision_recall_curve.png
│   ├── roc_curve.png
│   └── feature_importance.png
│
├── screenshots/
├── analysis.py
├── README.md
├── model_metrics.csv
├── feature_importance.csv
└── fraud_detection_predictions.csv
```

## How to Run the Project

1. Install the required libraries:

```bash
py -3.12 -m pip install pandas numpy matplotlib seaborn scikit-learn
```

2. Run the Python script:

```bash
py -3.12 analysis.py
```

## Key Findings
- Fraudulent transactions represent only a very small percentage of the dataset.
- The dataset is highly imbalanced, with approximately 99.83% genuine transactions.
- The model achieved high precision, meaning its fraud predictions were generally reliable.
- The model detected approximately 70.53% of fraudulent transactions in the test set.
- PR-AUC provides a useful evaluation of performance under severe class imbalance.

## Conclusion
This project demonstrates how Machine Learning can be used to identify potentially fraudulent credit card transactions. The Random Forest model achieved promising precision and recall results. However, further improvements are needed to detect more fraudulent transactions while controlling false alarms.

The model is an educational project and should not be treated as a production-ready fraud detection system.
