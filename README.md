# Customer_behavior_Data_Analysis
Data Analytics project showing Customer Behavior using Python, SQL, and Power BI

## Overview

Customer Behavior Analysis is an end-to-end data analytics project focused on understanding customer purchasing patterns, spending behavior, product preferences, and customer segments.

The project follows a complete data analytics workflow, starting with data loading and exploratory data analysis in Python, followed by data cleaning, SQL-based analysis using Microsoft SQL Server, and interactive dashboard development in Power BI.

## Dataset

The project uses a customer shopping behavior dataset in CSV format.

The dataset contains customer-related information, including:

Customer demographics and age
Product categories
Purchase amounts
Discounts and promotional usage
Review ratings
Subscription status
Purchase frequency

**Input file:** `customer_shopping_behavior.csv`

## Tools & Technologies

| Tool / Technology | Purpose |
|---|---|
| Python | Data processing and exploratory analysis |
| Pandas | Data loading, cleaning, transformation, and analysis |
| SQLAlchemy | Connecting Python to SQL Server |
| Microsoft SQL Server | Storing the processed dataset and running SQL queries |
| SQL Server Management Studio (SSMS) | Writing and executing SQL queries |
| Power BI | Creating the interactive dashboard |


## Project Workflow

###  1. Data Loading and Exploratory Data Analysis (EDA)

- Loaded the CSV dataset using Pandas.
- Inspected the dataset using head(), info(), and describe().
- Analyzed numerical and categorical columns.
- Identified missing values.

### 2. Data Cleaning and Transformation

- Handled missing review ratings using category-wise median imputation.
- Standardized column names.
- Created an age_group column using quartile-based segmentation.
- Converted purchase frequency into numerical day intervals.
- Checked redundancy between discount and promotional columns.
- Removed the redundant promo_code_used column.

### 3. SQL Server Integration

- Established a database connection using SQLAlchemy.
- Loaded the cleaned dataset into Microsoft SQL Server.
- Stored the processed data in the dbo.customer table.
- Performed SQL-based analysis to extract customer and purchasing insights.

### 4. Power BI Dashboard

- Connected Power BI to the analyzed customer data.
- Developed an interactive dashboard to present key business metrics and customer behavior patterns.

The report includes:

**Key metrics**
- Number of customers
- Average purchase amount
- Average review rating

**Visual analysis**
- Purchase amount by product category
- Customer distribution by subscription status
- Customer counts by product category
- Purchase amount by age group
- Customer counts by age group

**Interactive filters**
- Subscription status
- Gender
- Product category
- Shipping type

These visuals and filters allow users to explore the dataset from different customer and purchasing perspectives.

## Results

The project produces a cleaned and transformed customer dataset stored in Microsoft SQL Server, SQL-based analysis of customer shopping behavior, and an interactive Power BI dashboard.

The dashboard makes it possible to examine:
- How purchase amounts vary across product categories and age groups.
- How customers are distributed by subscription status and product category.
- How customer segments can be explored using gender, subscription, category, and shipping filters.


## Project Structure

```text
Customer-Behavior-Analysis/
│
├── dataset/
│   └── customer_shopping_behavior.csv
│
├── python/
│   ├── data_analysis_project.py
│   └── connect_sql.py
│
├── sql/
│   └── analysis_queries.sql
│
├── powerbi/
│   └── Customer_behavior_analysis.pbix
│
├── report/
│   └── project_report.pdf
│
└── README.md


*The structure above is a suggested repository layout. Adjust folder and file names to match the files committed to your repository.*
