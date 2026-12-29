
# House Price Prediction

## Project Overview
This project predicts house prices using Machine Learning and the Ames Housing dataset.

The main objective is to understand how different house features influence sale prices and build a Linear Regression model to predict house prices.

## Objectives
- Load and explore the housing dataset.
- Clean the data and handle missing values.
- Select important numerical features.
- Train a Linear Regression model.
- Evaluate model performance.
- Visualize actual and predicted house prices.

## Dataset
- Dataset: Ames Housing Dataset
- Total records: 2,930
- Total columns: 82
- Target variable: SalePrice

## Technologies Used
- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- VS Code

## Project Workflow

1. Load the Ames Housing dataset.
2. Inspect and clean the data.
3. Select numerical features.
4. Handle missing values using median imputation.
5. Split data into training and testing sets.
6. Train a Linear Regression model.
7. Predict house prices.
8. Evaluate model performance.
9. Generate visualizations.

## Selected Features
- Overall Quality
- Ground Living Area
- Garage Cars
- Total Basement Area
- Year Built
- Full Bathrooms
- Bedrooms Above Ground
- First Floor Area
- Lot Area

## Model Performance

| Evaluation Metric | Result |
|---|---:|
| MAE | $24,429.40 |
| RMSE | $39,172.58 |
| R² Score | 0.8086 |

The model achieved an R² score of 0.8086, explaining approximately 80.86% of the variation in house prices in the test dataset.

## Visualizations
1. Actual vs Predicted House Prices
2. Residual Distribution
3. Feature Correlation Heatmap
4. Linear Regression Feature Coefficients

## Generated Files
- house_price_predictions.csv
- model_metrics.csv
- feature_importance.csv

## How to Run

Install the required libraries:

```bash
py -3.12 -m pip install pandas numpy matplotlib seaborn scikit-learn
```

Run the analysis:

```bash
py -3.12 analysis.py
```

## Conclusion
This project demonstrates how Linear Regression can be used to predict house prices based on selected housing features.

The model provides a useful baseline for understanding house price prediction using Machine Learning.

