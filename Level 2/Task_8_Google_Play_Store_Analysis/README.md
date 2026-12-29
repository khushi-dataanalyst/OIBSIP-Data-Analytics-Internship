
# Google Play Store Data Analysis

## Project Overview

This project analyzes Google Play Store application data using Python. It explores app categories, ratings, reviews, installations, pricing and content ratings to identify useful patterns and business insights.

## Objectives

- Analyze Google Play Store applications.
- Identify the most popular app categories.
- Compare free and paid applications.
- Study app ratings and reviews.
- Analyze application installations.
- Explore app pricing patterns.
- Generate visualizations and business insights.

## Dataset

Dataset: Google Play Store Apps Dataset

Original dataset shape: 10,841 rows and 13 columns.

Important columns:
- App: Application name.
- Category: Application category.
- Rating: User rating.
- Reviews: Number of user reviews.
- Size: Application size.
- Installs: Number of installations.
- Type: Free or Paid.
- Price: Application price.
- Content Rating: Suitable audience.
- Genres: Application genre.

## Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- VS Code

## Data Cleaning

The following cleaning operations were performed:

1. Removed duplicate records.
2. Converted ratings to numeric values.
3. Converted reviews and installations to numeric values.
4. Cleaned application prices.
5. Converted application sizes into MB where possible.
6. Removed invalid and missing values from important analysis columns.
7. Standardized application type information.
8. Saved the cleaned dataset.

Final cleaned dataset: 8,892 rows and 14 columns.

Some missing application sizes were retained because the original dataset contains values such as "Varies with device".

## Exploratory Data Analysis

### 1. Application Categories

The Family category contains the highest number of applications, with 1,718 apps.

### 2. App Ratings

The average application rating is 4.19.

The Events category has the highest average rating of approximately 4.44 among categories containing at least 20 applications.

### 3. Free vs Paid Applications

- Free applications: 8,279
- Paid applications: 613

Free applications represent the majority of the analyzed dataset.

Average ratings:
- Free apps: 4.18
- Paid apps: 4.26

### 4. Application Installations

The Game category has the highest total installation count, approximately 31.54 billion.

Other popular categories include:
- Communication
- Social
- Productivity
- Tools

### 5. Application Pricing

- Number of paid apps: 613
- Average paid app price: approximately $13.97
- Highest listed price: $400

### 6. Content Ratings

Most applications have the Everyone content rating.

## Key Business Insights

1. Family is the largest category by number of applications.
2. Games lead in total installations.
3. Free applications dominate the dataset.
4. Paid applications have a slightly higher average rating.
5. Events has the highest average rating among categories with at least 20 apps.
6. The overall average application rating is 4.19.

## Business Recommendations

1. Developers can explore popular categories while identifying opportunities where competition is lower.
2. Game developers can study successful applications to understand factors behind high installations.
3. Developers should focus on app quality and user feedback to improve ratings.
4. Free apps can explore suitable monetization strategies such as advertisements or optional premium features.
5. Paid apps should provide strong value to justify their prices.
6. Developers should consider their target audience when choosing content ratings.

## Visualizations

The following charts were generated:

1. Top App Categories
2. Category-wise Ratings
3. Free vs Paid Applications
4. Category-wise Installations
5. Rating Distribution
6. Paid App Price Distribution
7. Content Rating Distribution

## Output Files

- `data/cleaned_googleplaystore.csv`
- `category_summary.csv`
- `app_type_summary.csv`
- `top_10_apps.csv`

## Project Structure

```text
Task_8_Google_Play_Store_Analysis/
│
├── data/
│   ├── googleplaystore.csv
│   └── cleaned_googleplaystore.csv
│
├── charts/
│   ├── top_app_categories.png
│   ├── category_ratings.png
│   ├── free_vs_paid.png
│   ├── category_installations.png
│   ├── rating_distribution.png
│   ├── paid_app_price_distribution.png
│   └── content_rating_distribution.png
│
├── screenshots/
├── analysis.py
├── README.md
├── category_summary.csv
├── app_type_summary.csv
└── top_10_apps.csv
```

## How to Run

Install the required libraries:

```bash
py -3.12 -m pip install pandas numpy matplotlib seaborn
```

Run the analysis:

```bash
py -3.12 analysis.py
```

## Conclusion

This project provides insights into Google Play Store applications through data cleaning, exploratory data analysis and visualization.

The analysis shows that Family is the largest app category, Games have the highest total installations, and free applications dominate the dataset.

These findings can help developers and businesses understand application trends and make more informed decisions.
