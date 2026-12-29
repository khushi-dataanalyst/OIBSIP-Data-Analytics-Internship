
# Nashville Housing Data Cleaning

## Project Overview
This project focuses on cleaning and preprocessing the Nashville Housing dataset using Python and Pandas.

The goal is to improve data quality by handling missing values, removing duplicates, standardizing formats, and organizing address information.

## Objectives
- Identify and handle missing values.
- Remove duplicate records.
- Standardize date formats.
- Correct inconsistent text values.
- Split property and owner addresses.
- Remove unnecessary columns.
- Generate visualizations to understand data quality.

## Dataset
- Dataset: Nashville Housing
- Original records: 56,477
- Original columns: 19

## Technologies Used
- Python
- Pandas
- Matplotlib
- Seaborn
- VS Code

## Data Cleaning Steps
1. Loaded the Nashville Housing dataset.
2. Checked and removed duplicate records.
3. Filled 29 missing property addresses using ParcelID.
4. Converted SaleDate into datetime format.
5. Standardized SoldAsVacant values.
6. Split PropertyAddress into street and city.
7. Split OwnerAddress into street, city, and state.
8. Removed OwnerAddress, TaxDistrict, and PropertyAddress.
9. Generated a missing-value report.
10. Saved the cleaned dataset as a CSV file.

## Results
- Original records: 56,477
- Duplicate records found: 0
- Property addresses filled: 29
- Final records: 56,477
- Final columns: 21

Some columns still contain missing values. These were retained rather than filled with potentially misleading values.

## Visualizations
The project generates:
- Missing Values by Column
- Distribution of Sale Prices
- Properties Sold as Vacant

## Project Structure
```text
Task_3_Data_Cleaning/
│
├── data/
│   ├── Nashville_Housing.csv
│   ├── cleaned_nashville_housing.csv
│   └── missing_values_report.csv
│
├── charts/
│   ├── missing_values.png
│   ├── sale_price_distribution.png
│   └── sold_as_vacant.png
│
├── screenshots/
├── analysis.py
└── README.md
```

## How to Run
Install the required libraries:

```bash
py -3.12 -m pip install pandas matplotlib seaborn
```

Run the analysis:

```bash
py -3.12 analysis.py
```

## Conclusion
This project demonstrates practical data-cleaning techniques using Python. The cleaned dataset and visualizations provide a better foundation for further data analysis.
