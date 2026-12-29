
# Wine Quality Prediction

## Project Overview

This project uses Machine Learning to predict wine quality based on its chemical properties.

The project combines red and white wine datasets and uses a Random Forest Classifier to classify wine quality into three categories: Low, Medium, and High.

## Objectives

- Analyse red and white wine datasets.
- Clean and prepare the data.
- Explore chemical properties of wine.
- Study the relationship between chemical features and wine quality.
- Build a Machine Learning classification model.
- Evaluate model performance.

## Dataset

Source: UCI Machine Learning Repository – Wine Quality Dataset.

- Original records: 6,497
- Records after removing duplicates: 5,320
- Original columns: 12 chemical and quality columns
- Additional column: Wine Type
- Target variable: Quality

## Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- VS Code

## Project Workflow

1. Load red and white wine datasets.
2. Combine both datasets.
3. Check missing values and duplicate records.
4. Remove duplicate records.
5. Perform exploratory data analysis.
6. Visualize wine quality distributions.
7. Prepare features for Machine Learning.
8. Divide quality scores into three categories.
9. Split data into training and testing sets.
10. Train a Random Forest Classifier.
11. Evaluate model performance.
12. Generate charts and save predictions.

## Machine Learning Model

**Algorithm:** Random Forest Classifier

Quality categories:

- Low: Quality scores 3–5
- Medium: Quality score 6
- High: Quality scores 7–9

## Model Performance

| Metric | Result |
|---|---:|
| Accuracy | 63.35% |
| Training Records | 4,256 |
| Testing Records | 1,064 |

The model achieved 63.35% accuracy on the test dataset.

## Classification Results

| Category | Precision | Recall | F1-score |
|---|---:|---:|---:|
| High | 0.54 | 0.58 | 0.56 |
| Low | 0.71 | 0.72 | 0.71 |
| Medium | 0.61 | 0.58 | 0.60 |

## Visualizations

1. Wine Quality Distribution
2. Red vs White Wine Distribution
3. Feature Correlation Heatmap
4. Wine Quality by Wine Type
5. Confusion Matrix
6. Feature Importance

## Generated Files

- wine_quality_predictions.csv
- feature_importance.csv
- model_metrics.csv

## How to Run

Install required libraries:

```bash
py -3.12 -m pip install pandas numpy matplotlib seaborn scikit-learn
```

Run the project:

```bash
py -3.12 analysis.py
```

## Conclusion

This project demonstrates how Machine Learning can be used to classify wine quality based on chemical properties.

The Random Forest Classifier achieved 63.35% accuracy on the test dataset. The project also helped identify patterns between wine characteristics and quality categories.
