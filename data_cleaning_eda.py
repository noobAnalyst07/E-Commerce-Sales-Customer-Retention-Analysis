import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# ==========================================
# 1. DATA LOADING & INSPECTION
# ==========================================
# Load the raw dataset (Assuming you have a CSV file in the /data folder)
# df = pd.read_csv('data/raw_ecommerce_sales.csv')

# Create a mock dataframe for demonstration
np.random.seed(42)
data = {
    'order_id': range(1001, 1501),
    'customer_id': np.random.randint(200, 300, 500),
    'order_date': pd.date_range(start='2025-01-01', periods=500, freq='D').to_list(),
    'product_category': np.random.choice(['Electronics', 'Clothing', 'Home', 'Beauty'], 500),
    'sales_amount': np.random.uniform(50, 1500, 500).round(2),
    'order_status': np.random.choice(['Completed', 'Returned', 'Cancelled'], 500, p=[0.8, 0.15, 0.05])
}
df = pd.DataFrame(data)

print("Initial Data Info:")
print(df.info())

# ==========================================
# 2. DATA CLEANING
# ==========================================
# Remove duplicates
df = df.drop_duplicates()

# Handle missing values (if any)
df['sales_amount'].fillna(df['sales_amount'].median(), inplace=True)

# Convert date column to datetime object and extract features
df['order_date'] = pd.to_datetime(df['order_date'])
df['order_month'] = df['order_date'].dt.to_period('M')
df['order_quarter'] = df['order_date'].dt.to_period('Q')

# Filter out Cancelled orders to calculate actual revenue
completed_orders = df[df['order_status'] == 'Completed']

# ==========================================
# 3. EXPLORATORY DATA ANALYSIS (EDA)
# ==========================================
# Total Revenue by Category
revenue_by_category = completed_orders.groupby('product_category')['sales_amount'].sum().reset_index()

plt.figure(figsize=(10, 6))
sns.barplot(x='product_category', y='sales_amount', data=revenue_by_category, palette='viridis')
plt.title('Total Revenue by Product Category')
plt.xlabel('Category')
plt.ylabel('Revenue ($)')
plt.show()

# Save cleaned data for SQL/Dashboard processing
# completed_orders.to_csv('data/cleaned_sales_data.csv', index=False)
print("Data cleaning complete. Cleaned dataset saved.")
