# Task 2: Customer Segmentation Analysis

## 1. Project Overview

Customer Segmentation Analysis is a data analytics project that groups customers based on their purchasing behaviour using RFM Analysis and K-Means Clustering.

The main objective is to understand customer behaviour, identify valuable customers, and help businesses develop targeted marketing strategies.

## 2. Objectives

- Analyse customer purchasing behaviour.
- Perform Recency, Frequency and Monetary (RFM) analysis.
- Apply K-Means clustering to group similar customers.
- Use the Elbow Method to help determine the optimal number of clusters.
- Identify different customer segments.
- Provide actionable business recommendations.

## 3. Dataset Information

**Dataset:** Online Retail Dataset

**Source:** UCI Machine Learning Repository

**Original Records:** 541,909

**Total Columns:** 8

Important columns:
- InvoiceNo
- StockCode
- Description
- Quantity
- InvoiceDate
- UnitPrice
- CustomerID
- Country

## 4. Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- VS Code

## 5. Project Workflow

### Step 1: Data Loading
Loaded the Online Retail Excel dataset using Pandas.

### Step 2: Data Exploration
- Checked dataset dimensions.
- Examined column names and data types.
- Identified missing values.
- Checked duplicate records.

### Step 3: Data Cleaning
- Removed duplicate records.
- Removed records with missing customer IDs or invalid invoice dates.
- Removed cancelled invoices.
- Removed non-positive quantities and prices.
- Converted columns into appropriate data types.
- Calculated total purchase amount using Quantity × UnitPrice.

**Original Records:** 541,909

**Cleaned Records:** 392,692

### Step 4: RFM Analysis

RFM stands for:

- **Recency:** How recently a customer made a purchase.
- **Frequency:** How many unique invoices a customer generated.
- **Monetary:** Total amount spent by a customer.

RFM analysis helps understand customer purchasing behaviour.

### Step 5: K-Means Clustering

Applied K-Means clustering to group customers with similar purchasing patterns.

StandardScaler was used to standardize the transformed RFM values before clustering.

### Step 6: Elbow Method

Used the Elbow Method to examine different cluster counts and select a reasonable number of clusters.

The project initially uses four clusters (K = 4).

### Step 7: Customer Segmentation

Identified four customer segments:

1. High Value Customers
2. Loyal Customers
3. Potential Customers
4. At Risk Customers

## 6. Key Results

- Original records: 541,909
- Cleaned records: 392,692
- Customers analysed: 4,338
- Number of clusters: 4
- Silhouette Score: 0.3375

### Customer Segment Distribution

| Customer Segment | Number of Customers |
|---|---:|
| At Risk Customers | 1,622 |
| Loyal Customers | 1,166 |
| Potential Customers | 837 |
| High Value Customers | 713 |

The largest segment is At Risk Customers, indicating an opportunity for customer re-engagement campaigns.

The silhouette score indicates some cluster separation, although overlap remains between customer groups.

## 7. Visualizations

The following charts were generated:

1. RFM Distribution
2. Elbow Method
3. Customer Distribution by Segment
4. Customer Cluster Scatter Plot

All visualizations are saved inside the `charts` folder.

## 8. Business Recommendations

**1. High Value Customers**
- Provide exclusive offers and loyalty rewards.
- Offer premium customer benefits.

**2. Loyal Customers**
- Encourage repeat purchases.
- Introduce membership and reward programmes.

**3. Potential Customers**
- Provide personalized discounts.
- Encourage customers to purchase more frequently.

**4. At Risk Customers**
- Run customer re-engagement campaigns.
- Send special offers to encourage customers to return.

## 9. Project Structure

```text
Task_2_Customer_Segmentation/
│
├── data/
│   └── Online Retail.xlsx
│
├── charts/
│   ├── rfm_distribution.png
│   ├── elbow_method.png
│   ├── customer_segments.png
│   └── customer_cluster_scatter.png
│
├── analysis.py
├── cleaned_online_retail.csv
├── rfm_analysis.csv
├── customer_segments.csv
├── cluster_summary.csv
└── README.md
```

## 10. How to Run the Project

Install the required libraries:

```bash
py -m pip install pandas numpy matplotlib seaborn scikit-learn openpyxl
```

Run the Python analysis:

```bash
py -3.12 analysis.py
```

## 11. Conclusion

This project demonstrates how RFM analysis and K-Means clustering can be used to understand customer purchasing behaviour and identify meaningful customer groups.

The analysis provides useful insights that can help businesses improve customer retention, develop targeted marketing campaigns and build stronger customer relationships.

---

**Project:** Oasis Infobyte Data Analytics Internship

**Task:** Level 1 - Task 2

**Domain:** Data Analytics and Machine Learning