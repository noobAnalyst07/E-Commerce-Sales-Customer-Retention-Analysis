# E-Commerce-Sales-Customer-Retention-Analysis
End-to-end Data Analytics project analyzing 50k+ e-commerce records using Python, SQL, and Power BI to improve customer retention.
# 📊 E-Commerce Sales & Customer Retention Analysis

## 📝 Project Overview
This project focuses on analyzing an e-commerce dataset of over 50,000+ customer records to uncover buying patterns, monthly sales trends, and customer retention metrics. The goal of this analysis is to provide actionable data-driven insights to improve customer lifetime value (LTV) and reduce churn.

## 🛠️ Tech Stack & Tools Used
* **Programming Language:** Python (Pandas, NumPy, Matplotlib, Seaborn)
* **Database / Querying:** SQL (MySQL/PostgreSQL)
* **Data Visualization:** Power BI / Tableau
* **Spreadsheet:** Advanced MS Excel (Pivot Tables, VLOOKUP)

## 🎯 Key Objectives
1. Perform comprehensive data cleaning to ensure 100% data accuracy.
2. Calculate key business metrics including Customer Acquisition Cost (CAC) and Lifetime Value (LTV).
3. Identify drop-offs in customer retention across different quarters.
4. Build an interactive dashboard to visualize KPIs for stakeholders.

## 📂 Repository Structure
* `/data` - Contains the raw and cleaned datasets (CSV files).
* `/sql_queries` - Contains the `.sql` files used for extracting business metrics.
* `/notebooks` - Jupyter Notebooks (`.ipynb`) showing the step-by-step EDA and Data Cleaning process in Python.
* `/dashboard` - Contains the Power BI (`.pbix`) or Tableau file and exported PDF reports.

## ⚙️ Process & Methodology

### 1. Data Cleaning & Pre-processing (Python)
* Handled missing values (Nulls/NaNs) using median imputation and forward-filling.
* Removed duplicate transaction records to prevent revenue inflation.
* Standardized date formats and extracted meaningful features like 'Month', 'Quarter', and 'Year'.

### 2. Data Extraction (SQL)
Used advanced SQL techniques (Joins, CTEs, Window Functions) to extract deeper insights. 
*Example Query to find Repeat Customers:*
```sql
WITH CustomerOrders AS (
    SELECT customer_id, COUNT(order_id) as total_orders
    FROM sales_data
    GROUP BY customer_id
)
SELECT * FROM CustomerOrders WHERE total_orders > 1;
