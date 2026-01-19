import numpy as np
import pandas as pd  
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime


# Set style for better visualizations
plt.style.use('seaborn-v0_8-darkgrid')
sns.set_palette("husl")

print("="*70)
print("SALES PERFORMANCE ANALYSIS - EDA PROJECT")
print("="*70)


# ====================================================================
# STEP 1: DATA GENERATION (Simulating Real Sales Data)
# ====================================================================
print("\n[STEP 1] Generating Sales Dataset...")


np.random.seed(42)  # For reproducibility

# Define business parameters
products = ['Laptop', 'Phone', 'Tablet', 'Headphones', 'Watch', 'Camera', 'Speaker', 'Monitor']
categories = ['Electronics', 'Electronics', 'Electronics', 'Accessories', 'Accessories', 'Electronics', 'Accessories', 'Electronics']
regions = ['North', 'South', 'East', 'West']
cities = {
    'North': ['New York', 'Boston', 'Chicago'],
    'South': ['Miami', 'Atlanta', 'Houston'],
    'East': ['Philadelphia', 'Baltimore', 'Charlotte'],
    'West': ['Los Angeles', 'San Francisco', 'Seattle']
}
unit_prices = [999, 699, 399, 149, 299, 799, 199, 349]

# Generate sales data
sales_records = []
order_id = 1000

for month in range(1,13):
    num_orders = np.random.randint(80, 120)

    for _ in range(num_orders):
        product_idx = np.random.randint(0, len(products))
        region = np.random.choice(regions)
        city = np.random.choice(cities[region])
        quantity = np.random.randint(1, 4)
        unit_price = unit_prices[product_idx]


    # Calculate financials
    revenue = unit_price * quantity
    cost_rateo = revenue * np.random.uniform(0.6, 0.8)
    cost = revenue - cost_rateo
    profit = revenue - cost


    # Customer type
    customer_type = np.random.choice(['New', 'Returning'], p=[0.35, 0.65])
        
    # Generate date
    day = np.random.randint(1, 29)
    date = datetime(2024, month, day)
        
    sales_records.append({
            'Order_ID': order_id,
            'Date': date,
            'Product': products[product_idx],
            'Category': categories[product_idx],
            'Region':   region,
            'City': city,
            'Quantity': quantity,
            'Unit_Price': unit_price,
            'Revenue': revenue,
            'Cost': cost,
            'Profit': profit,
            'Customer_Type': customer_type
        })
        
    order_id += 1

# Create DataFrame
df = pd.DataFrame(sales_records)

print(f"✓ Dataset generated with {len(df)} transactions")
print(f"✓ Date Range: {df['Date'].min().date()} to {df['Date'].max().date()}")

# ====================================================================
# STEP 2: DATA EXPLORATION & UNDERSTANDING
# ====================================================================

print("\n[STEP 2] Data Exploration...")

print("\n--- Dataset Overview ---")
print(df.head())

print("\n--- Dataset Info ---")
print(df.info())

print("\n--- Statistical Summary ---")
print(df.describe())

print("\n--- Missing Values Check ---")
print(df.isnull().sum())

print("\n--- Data Types ---")
print(df.dtypes)

# ====================================================================
# STEP 3: DATA PREPARATION
# ====================================================================
print("\n[STEP 3] Data Preparation...")

# Extract time-based features
df['Year'] = df['Date'].dt.year
df['Month'] = df['Date'].dt.month
df['Month_Name'] = df['Date'].dt.strftime('%B')
df['Quarter'] = df['Date'].dt.quarter
df['Day_of_Week'] = df['Date'].dt.day_name()
df['Week'] = df['Date'].dt.isocalendar().week

# Calculate profit margin
df['Profit_Margin'] = (df['Profit'] / df['Revenue']) * 100

print("✓ Created time-based features (Year, Month, Quarter, Week)")
print("✓ Calculated Profit Margin")

# ====================================================================
# STEP 4: KEY METRICS & KPIs
# ====================================================================
print("\n[STEP 4] Calculating Key Performance Indicators...")

total_revenue = df['Revenue'].sum()
total_profit = df['Profit'].sum()
total_orders = len(df)
avg_order_value = df['Revenue'].mean()
avg_profit_margin = df['Profit_Margin'].mean()
total_customers = df['Order_ID'].nunique()
new_customers = len(df[df['Customer_Type'] == 'New'])
retention_rate = ((total_orders - new_customers) / total_orders) * 100

print(f"""
{'='*50}
KEY PERFORMANCE INDICATORS (KPIs)
{'='*50}
Total Revenue:           ${total_revenue:,.2f}
Total Profit:            ${total_profit:,.2f}
Total Orders:            {total_orders:,}
Average Order Value:     ${avg_order_value:,.2f}
Average Profit Margin:   {avg_profit_margin:.2f}%
New Customers:           {new_customers:,}
Customer Retention:      {retention_rate:.2f}%
{'='*50}
""")

# ====================================================================
# STEP 5: EXPLORATORY DATA ANALYSIS
# ====================================================================
print("\n[STEP 5] Performing Exploratory Data Analysis...")

# Create figure for all visualizations
fig = plt.figure(figsize=(20, 12))

# ----- 5.1: Monthly Revenue Trend -----
print("\n5.1 Analyzing Monthly Revenue Trends...")
monthly_revenue = df.groupby('Month_Name')['Revenue'].sum().reindex([
    'January', 'February', 'March', 'April', 'May', 'June',
    'July', 'August', 'September', 'October', 'November', 'December'
])

ax1 = plt.subplot(2, 3, 1)
monthly_revenue.plot(kind='line', marker='o', linewidth=2, markersize=8, color='#3b82f6', ax=ax1)
ax1.set_title('Monthly Revenue Trend', fontsize=14, fontweight='bold')
ax1.set_xlabel('Month', fontsize=11)
ax1.set_ylabel('Revenue ($)', fontsize=11)
ax1.grid(True, alpha=0.3)
plt.xticks(rotation=45, ha='right')

# ----- 5.2: Top 5 Products by Revenue -----
print("5.2 Identifying Top Performing Products...")
top_products = df.groupby('Product')['Revenue'].sum().sort_values(ascending=False).head(5)

ax2 = plt.subplot(2, 3, 2)
top_products.plot(kind='barh', color='#10b981', ax=ax2)
ax2.set_title('Top 5 Products by Revenue', fontsize=14, fontweight='bold')
ax2.set_xlabel('Revenue ($)', fontsize=11)
ax2.set_ylabel('Product', fontsize=11)

# ----- 5.3: Sales by Region -----
print("5.3 Analyzing Regional Performance...")
region_sales = df.groupby('Region')['Revenue'].sum()

ax3 = plt.subplot(2, 3, 3)
colors = ['#3b82f6', '#10b981', '#f59e0b', '#ef4444']
wedges, texts, autotexts = ax3.pie(region_sales, labels=region_sales.index, autopct='%1.1f%%',
                                     colors=colors, startangle=90)
ax3.set_title('Revenue Distribution by Region', fontsize=14, fontweight='bold')
for autotext in autotexts:
    autotext.set_color('white')
    autotext.set_fontweight('bold')

# ----- 5.4: Category Performance -----
print("5.4 Comparing Category Performance...")
category_performance = df.groupby('Category').agg({
    'Revenue': 'sum',
    'Profit': 'sum',
    'Order_ID': 'count'
}).rename(columns={'Order_ID': 'Orders'})

ax4 = plt.subplot(2, 3, 4)
category_performance['Revenue'].plot(kind='bar', color='#8b5cf6', ax=ax4)
ax4.set_title('Revenue by Category', fontsize=14, fontweight='bold')
ax4.set_xlabel('Category', fontsize=11)
ax4.set_ylabel('Revenue ($)', fontsize=11)
plt.xticks(rotation=45, ha='right')

# ----- 5.5: Profit Margin Distribution -----
print("5.5 Analyzing Profit Margins...")
ax5 = plt.subplot(2, 3, 5)
df['Profit_Margin'].hist(bins=30, color='#ec4899', alpha=0.7, edgecolor='black', ax=ax5)
ax5.set_title('Profit Margin Distribution', fontsize=14, fontweight='bold')
ax5.set_xlabel('Profit Margin (%)', fontsize=11)
ax5.set_ylabel('Frequency', fontsize=11)
ax5.axvline(df['Profit_Margin'].mean(), color='red', linestyle='--', linewidth=2, label=f'Mean: {df["Profit_Margin"].mean():.1f}%')
ax5.legend()

# ----- 5.6: Customer Type Analysis -----
print("5.6 Analyzing Customer Segments...")
customer_revenue = df.groupby('Customer_Type')['Revenue'].sum()

ax6 = plt.subplot(2, 3, 6)
customer_revenue.plot(kind='bar', color=['#f59e0b', '#3b82f6'], ax=ax6)
ax6.set_title('Revenue by Customer Type', fontsize=14, fontweight='bold')
ax6.set_xlabel('Customer Type', fontsize=11)
ax6.set_ylabel('Revenue ($)', fontsize=11)
plt.xticks(rotation=0)

plt.tight_layout()
plt.savefig('sales_eda_dashboard.png', dpi=300, bbox_inches='tight')
print("\n✓ Visualizations saved as 'sales_eda_dashboard.png'")
plt.show()

# ====================================================================
# STEP 6: DEEPER INSIGHTS & ANALYSIS
# ====================================================================
print("\n[STEP 6] Generating Deeper Insights...")

# 6.1 Quarterly Performance
print("\n--- Quarterly Performance ---")
quarterly_stats = df.groupby('Quarter').agg({
    'Revenue': 'sum',
    'Profit': 'sum',
    'Order_ID': 'count'
}).rename(columns={'Order_ID': 'Orders'})
print(quarterly_stats)

# 6.2 Best Selling Products
print("\n--- Top 5 Best Selling Products (by Quantity) ---")
best_sellers = df.groupby('Product')['Quantity'].sum().sort_values(ascending=False).head(5)
print(best_sellers)

# 6.3 Most Profitable Products
print("\n--- Top 5 Most Profitable Products ---")
most_profitable = df.groupby('Product')['Profit'].sum().sort_values(ascending=False).head(5)
print(most_profitable)

# 6.4 Regional City Analysis
print("\n--- Top 5 Cities by Revenue ---")
city_revenue = df.groupby(['Region', 'City'])['Revenue'].sum().sort_values(ascending=False).head(5)
print(city_revenue)

# 6.5 Average Order Value by Region
print("\n--- Average Order Value by Region ---")
aov_by_region = df.groupby('Region')['Revenue'].mean().sort_values(ascending=False)
print(aov_by_region)

# ====================================================================
# STEP 7: CORRELATION ANALYSIS
# ====================================================================
print("\n[STEP 7] Correlation Analysis...")

# Select numeric columns for correlation
numeric_cols = ['Quantity', 'Unit_Price', 'Revenue', 'Cost', 'Profit', 'Profit_Margin']
correlation_matrix = df[numeric_cols].corr()

plt.figure(figsize=(10, 8))
sns.heatmap(correlation_matrix, annot=True, cmap='coolwarm', center=0, 
            square=True, linewidths=1, fmt='.2f')
plt.title('Correlation Matrix - Sales Metrics', fontsize=16, fontweight='bold')
plt.tight_layout()
plt.savefig('correlation_matrix.png', dpi=300, bbox_inches='tight')
print("✓ Correlation matrix saved as 'correlation_matrix.png'")
plt.show()

# ====================================================================
# STEP 8: KEY FINDINGS & RECOMMENDATIONS
# ====================================================================
print("\n[STEP 8] Key Findings & Business Recommendations...")

print(f"""
{'='*70}
KEY FINDINGS FROM EDA
{'='*70}

1. REVENUE INSIGHTS:
   • Total Revenue: ${total_revenue:,.2f}
   • Average Order Value: ${avg_order_value:,.2f}
   • Top Product: {top_products.index[0]} (${top_products.values[0]:,.2f})
   
2. PROFITABILITY:
   • Total Profit: ${total_profit:,.2f}
   • Average Profit Margin: {avg_profit_margin:.2f}%
   • Most Profitable Product: {most_profitable.index[0]}
   
3. CUSTOMER BEHAVIOR:
   • Customer Retention Rate: {retention_rate:.2f}%
   • New Customers: {new_customers:,}
   • Returning Customers: {total_orders - new_customers:,}
   
4. REGIONAL PERFORMANCE:
   • Best Region: {region_sales.idxmax()} (${region_sales.max():,.2f})
   • Worst Region: {region_sales.idxmin()} (${region_sales.min():,.2f})
   
5. PRODUCT PERFORMANCE:
   • Electronics generates {(df[df['Category']=='Electronics']['Revenue'].sum()/total_revenue*100):.1f}% of revenue
   • Top 3 products contribute {(top_products.head(3).sum()/total_revenue*100):.1f}% of total revenue

{'='*70}
BUSINESS RECOMMENDATIONS
{'='*70}

1. INVENTORY MANAGEMENT:
   → Focus on top 3 products: {', '.join(top_products.head(3).index)}
   → These generate {(top_products.head(3).sum()/total_revenue*100):.1f}% of revenue
   
2. REGIONAL STRATEGY:
   → Invest more in {region_sales.idxmax()} region (highest revenue)
   → Improve marketing in {region_sales.idxmin()} region (needs attention)
   
3. CUSTOMER RETENTION:
   → Retention rate is {retention_rate:.2f}%
   → Implement loyalty program to increase repeat purchases
   
4. PROFIT OPTIMIZATION:
   → Average profit margin is {avg_profit_margin:.2f}%
   → Review pricing strategy for low-margin products
   
5. SEASONAL PLANNING:
   → Analyze quarterly trends for inventory planning
   → Q{quarterly_stats['Revenue'].idxmax()} shows highest performance

{'='*70}
""")

# ====================================================================
# STEP 9: EXPORT RESULTS
# ====================================================================
print("\n[STEP 9] Exporting Analysis Results...")

# Save main dataset
df.to_csv('sales_data_analysis.csv', index=False)
print("✓ Full dataset saved as 'sales_data_analysis.csv'")

# Save summary statistics
summary_stats = pd.DataFrame({
    'Metric': ['Total Revenue', 'Total Profit', 'Total Orders', 'Avg Order Value', 
               'Profit Margin %', 'Retention Rate %'],
    'Value': [f'${total_revenue:,.2f}', f'${total_profit:,.2f}', total_orders, 
              f'${avg_order_value:,.2f}', f'{avg_profit_margin:.2f}%', f'{retention_rate:.2f}%']
})
summary_stats.to_csv('summary_statistics.csv', index=False)
print("✓ Summary statistics saved as 'summary_statistics.csv'")

# Save product performance
product_performance = df.groupby('Product').agg({
    'Revenue': 'sum',
    'Profit': 'sum',
    'Quantity': 'sum',
    'Order_ID': 'count'
}).rename(columns={'Order_ID': 'Orders'}).sort_values('Revenue', ascending=False)
product_performance.to_csv('product_performance.csv')
print("✓ Product performance saved as 'product_performance.csv'")

print("\n" + "="*70)
print("ANALYSIS COMPLETE!")
print("="*70)
print("\nGenerated Files:")
print("1. sales_data_analysis.csv - Full dataset")
print("2. summary_statistics.csv - Key metrics")
print("3. product_performance.csv - Product analysis")
print("4. sales_eda_dashboard.png - Main visualizations")
print("5. correlation_matrix.png - Correlation heatmap")
print("\n" + "="*70)

