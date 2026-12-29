# Retail Sales Exploratory Data Analysis (EDA)

## 1. Project Overview

The Retail Sales Exploratory Data Analysis project focuses on analysing retail transaction data to understand sales performance, customer purchasing patterns and product category performance.

Python is used for data cleaning, statistical analysis and data visualisation. An interactive dashboard built using Streamlit and Plotly allows users to explore sales data through different filters and visualisations.

## 2. Project Objectives

- Understand the structure and characteristics of retail sales data.
- Identify missing values, duplicate records and data quality issues.
- Analyse monthly and quarterly sales trends.
- Study customer demographics based on age and gender.
- Compare revenue across product categories.
- Explore relationships between numerical variables.
- Generate meaningful business insights and recommendations.
- Build an interactive retail sales dashboard.

## 3. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Programming language |
| Pandas | Data manipulation and analysis |
| NumPy | Numerical operations |
| Matplotlib | Data visualisation |
| Seaborn | Statistical visualisation |
| Plotly | Interactive charts |
| Streamlit | Interactive dashboard |
| VS Code | Development environment |

## 4. Dataset Description

The project uses a retail sales dataset containing:

- **Total Records:** 1,000
- **Total Columns:** 9
- **Date Range:** 1 January 2023 – 1 January 2024

### Dataset Columns

1. Transaction ID
2. Date
3. Customer ID
4. Gender
5. Age
6. Product Category
7. Quantity
8. Price per Unit
9. Total Amount

## 5. Project Workflow

### Step 1: Data Loading
Loaded the retail sales CSV dataset using Pandas.

### Step 2: Data Exploration
Examined dataset dimensions, column names, data types and statistical summaries.

### Step 3: Data Cleaning
- Checked missing values.
- Checked duplicate records.
- Converted the Date column into datetime format.
- Validated sales amounts using Quantity × Price per Unit.
- Checked for invalid or non-positive quantities and prices.
- Exported the cleaned dataset.

### Step 4: Exploratory Data Analysis
Performed:
- Descriptive statistical analysis.
- Monthly sales analysis.
- Quarterly sales analysis.
- Gender-based analysis.
- Customer age group analysis.
- Product category analysis.
- Correlation analysis.

### Step 5: Data Visualisation
Created charts to understand sales trends, customer demographics, category performance and numerical relationships.

### Step 6: Interactive Dashboard
Developed a Streamlit dashboard with interactive filters, KPI metrics, charts, key business insights and business recommendations.

## 6. Key Findings

Based on the complete dataset:

- **Total Revenue:** ₹4,56,000
- **Total Transactions:** 1,000
- **Average Transaction Value:** ₹456
- **Total Quantity Sold:** 2,514 units
- **Highest Revenue Category:** Electronics (₹1,56,905)
- **Highest Revenue Gender:** Female (₹2,32,840)
- **Highest Revenue Age Group:** 51–60 (₹1,00,085)
- **Highest Revenue Complete Month:** May 2023 (₹53,150)
- **Highest Revenue Complete Quarter:** Q4 2023 (₹1,26,190)

Note: January 2024 contains data for only one day, so January 2024 and Q1 2024 are incomplete periods.

## 7. Key Business Recommendations

1. Focus on high-revenue product categories through inventory planning and suitable promotions.
2. Develop customer engagement campaigns based on demographic findings.
3. Use monthly and quarterly trends to plan seasonal promotions.
4. Test product bundles and cross-selling strategies to increase average transaction value.
5. Monitor revenue, transaction count and category performance regularly.

## 8. Project Structure

```text
Task_1_Retail_Sales_EDA/
│
├── data/
│   ├── retail_sales_dataset.csv
│   └── cleaned_retail_sales.csv
│
├── charts/
│   ├── monthly_sales_trend.png
│   ├── quarterly_sales.png
│   ├── gender_distribution.png
│   ├── gender_revenue.png
│   ├── age_group_distribution.png
│   ├── age_group_revenue.png
│   ├── age_distribution.png
│   ├── category_revenue.png
│   ├── category_quantity.png
│   ├── category_distribution.png
│   ├── top_10_customers.png
│   ├── correlation_heatmap.png
│   └── category_sales_boxplot.png
│
├── analysis.py
├── app.py
└── README.md
```

## 9. How to Run the Project

### Install required libraries

```bash
py -m pip install pandas numpy matplotlib seaborn streamlit plotly
```

### Run the analysis

```bash
py analysis.py
```

### Run the interactive dashboard

```bash
py -m streamlit run app.py
```

Open the local URL displayed in the terminal to access the dashboard.

## 10. Limitations

- The dataset contains product categories but does not contain individual product names. Therefore, individual top-selling products cannot be identified.
- The dataset contains only one day of records in January 2024.
- Customer transaction records do not provide sufficient repeat-purchase history for meaningful customer loyalty analysis.
- Business recommendations are based on the available dataset and should be tested against future sales results.

## 11. Conclusion

This project demonstrates the use of Python for retail sales data exploration, cleaning, statistical analysis and visualisation. The interactive Streamlit dashboard provides an accessible way to explore sales performance and customer patterns.

The findings help identify high-performing categories, customer segments and sales periods, while the recommendations provide possible directions for improving retail business performance.

---

**Project:** Retail Sales Exploratory Data Analysis  
**Internship:** Oasis Infobyte Data Analytics Internship  
**Level:** Level 1 – Task 1 