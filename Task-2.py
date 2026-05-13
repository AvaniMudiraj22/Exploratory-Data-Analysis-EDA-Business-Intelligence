import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import sqlite3
from datetime import datetime, timedelta

# --- STEP 0: DATA PREPARATION (Mock Data for Demo) ---
# This ensures the code runs immediately in your VS Code environment.
np.random.seed(42)
data_size = 200
data = {
    'transaction_id': range(1, data_size + 1),
    'date': [(datetime.now() - timedelta(days=np.random.randint(0, 365))).strftime('%Y-%m-%d') for _ in range(data_size)],
    'signup_date': [(datetime.now() - timedelta(days=np.random.randint(0, 365))).strftime('%Y-%m-%d') for _ in range(data_size)],
    'product_name': np.random.choice(['Laptop', 'Monitor', 'Keyboard', 'Mouse', 'Desk Lamp'], data_size),
    'category': np.random.choice(['Electronics', 'Furniture', 'Accessories'], data_size),
    'revenue': np.random.uniform(20, 1500, data_size),
    'marketing_spend': np.random.uniform(5, 300, data_size),
    'customer_age': np.random.randint(18, 65, data_size)
}
df = pd.DataFrame(data)
df['date'] = pd.to_datetime(df['date'])
df['signup_date'] = pd.to_datetime(df['signup_date'])

# --- STEP 1: DESCRIPTIVE STATISTICS & UNIVARIATE ANALYSIS ---
print("--- 1. DESCRIPTIVE STATISTICS ---")
print(df[['revenue', 'marketing_spend', 'customer_age']].describe())
print("\n--- CATEGORICAL DISTRIBUTION ---")
print(df['category'].value_counts())

# Visualization: Distributions
plt.figure(figsize=(12, 5))
plt.subplot(1, 2, 1)
sns.histplot(df['revenue'], kde=True, color='blue')
plt.title('Distribution of Revenue')

plt.subplot(1, 2, 2)
sns.countplot(x='category', data=df, palette='viridis')
plt.title('Transactions per Category')
plt.show()

# --- STEP 2: SQL FOR BUSINESS QUESTIONS ---
# Creating an in-memory SQL database from our dataframe
conn = sqlite3.connect(':memory:')
df.to_sql('sales_table', conn, index=False)

print("\n--- 2. SQL QUERY RESULTS ---")

# Question: Top 5 products by revenue in the last 6 months
query_top_products = """
SELECT product_name, SUM(revenue) as total_revenue
FROM sales_table
WHERE date >= date('now', '-6 months')
GROUP BY product_name
ORDER BY total_revenue DESC
LIMIT 5;
"""
print("Top 5 Products (Last 6 Months):")
print(pd.read_sql_query(query_top_products, conn))

# Question: Monthly user acquisition trend
query_acquisition = """
SELECT strftime('%Y-%m', signup_date) as month, COUNT(transaction_id) as new_users
FROM sales_table
GROUP BY month
ORDER BY month ASC;
"""
print("\nMonthly Acquisition Trend:")
print(pd.read_sql_query(query_acquisition, conn))

# --- STEP 3: MULTIVARIATE ANALYSIS & CORRELATION ---
print("\n--- 3. MULTIVARIATE ANALYSIS ---")

# Correlation Heatmap
plt.figure(figsize=(8, 6))
sns.heatmap(df.corr(numeric_only=True), annot=True, cmap='coolwarm', fmt='.2f')
plt.title('Correlation Matrix')
plt.show()

# Relationship: Marketing Spend vs Revenue
plt.figure(figsize=(8, 6))
sns.scatterplot(data=df, x='marketing_spend', y='revenue', hue='category', style='category')
plt.title('Marketing Spend vs. Revenue by Category')
plt.grid(True)
plt.show()

print("\nTask Complete. Data visualizations generated.")