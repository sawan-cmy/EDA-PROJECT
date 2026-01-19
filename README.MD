# Sales Performance Analysis - EDA Project

## 📊 Project Overview

This project performs **Exploratory Data Analysis (EDA)** on sales data to extract actionable business insights. The analysis generates synthetic sales data and provides comprehensive visualizations, statistical summaries, and key performance indicators (KPIs).

## 🎯 Objectives

- Generate realistic sales transaction data
- Explore data patterns and relationships
- Identify top-performing products and regions
- Analyze customer behavior and retention
- Calculate key performance metrics
- Provide data-driven business recommendations

## 📁 Project Structure

```
EDA PROJECT/
├── sales_eda_analysis.py          # Main analysis script
├── sales_data_analysis.csv        # Full dataset (output)
├── summary_statistics.csv         # Key metrics summary (output)
├── product_performance.csv        # Product-level analysis (output)
├── sales_eda_dashboard.png        # Visualization dashboard (output)
├── correlation_matrix.png         # Correlation heatmap (output)
└── README.MD                      # This file
```

## 🔧 Requirements

### Python Version
- Python 3.12+

### Required Libraries
```
numpy
pandas
matplotlib
seaborn
```

## 📦 Installation

### 1. Set up Virtual Environment
```bash
python -m venv .venv
.venv\Scripts\activate  # On Windows
```

### 2. Install Required Packages
```bash
pip install numpy pandas matplotlib seaborn
```

## 🚀 Usage

Run the analysis script:
```bash
python sales_eda_analysis.py
```

The script will:
1. Generate 1,000+ synthetic sales records
2. Perform data exploration and quality checks
3. Create time-based features
4. Calculate KPIs and business metrics
5. Generate visualizations and charts
6. Produce correlation analysis
7. Export results to CSV files
8. Display key findings and recommendations

## 📊 Analysis Sections

### Step 1: Data Generation
- Creates synthetic sales data for 2024
- Includes 8 products across 4 regions
- Generates 80-120 orders per month
- Realistic pricing and profit margins

### Step 2: Data Exploration
- Dataset overview and sample records
- Data types and missing values check
- Statistical summary of all columns

### Step 3: Data Preparation
- Extract time features (Year, Month, Quarter, Week, Day of Week)
- Calculate profit margins
- Feature engineering for analysis

### Step 4: Key Performance Indicators
- Total Revenue
- Total Profit
- Average Order Value
- Profit Margin %
- Customer Retention Rate
- New vs Returning Customers

### Step 5: Exploratory Data Analysis
Generates 6 key visualizations:
1. **Monthly Revenue Trend** - Line chart showing revenue patterns over 12 months
2. **Top 5 Products by Revenue** - Horizontal bar chart
3. **Revenue Distribution by Region** - Pie chart
4. **Revenue by Category** - Bar chart (Electronics vs Accessories)
5. **Profit Margin Distribution** - Histogram with mean line
6. **Revenue by Customer Type** - Comparison of New vs Returning customers

### Step 6: Deeper Insights
- Quarterly performance analysis
- Best-selling products by quantity
- Most profitable products
- Top cities by revenue
- Average order value by region

### Step 7: Correlation Analysis
- Heatmap showing relationships between numeric variables
- Identifies strong correlations between metrics

### Step 8: Key Findings & Recommendations
- Revenue and profitability insights
- Customer behavior analysis
- Regional performance comparison
- Product performance rankings
- Strategic business recommendations

### Step 9: Export Results
- **sales_data_analysis.csv** - Complete dataset with all calculations
- **summary_statistics.csv** - Key metrics summary
- **product_performance.csv** - Product-level analytics
- **sales_eda_dashboard.png** - Main visualizations (6 subplots)
- **correlation_matrix.png** - Correlation heatmap

## 📈 Key Features

### Data Coverage
- **Time Period**: Full Year 2024
- **Products**: 8 different products
- **Categories**: Electronics, Accessories
- **Regions**: North, South, East, West
- **Cities**: 12 major US cities
- **Transactions**: 1,000+ orders

### Metrics Calculated
- Revenue and Profit
- Profit Margins %
- Customer Lifetime Value indicators
- Regional performance metrics
- Category-level analytics
- Seasonal trends

### Visualizations
- Line charts for trends
- Bar charts for comparisons
- Pie charts for distribution
- Histograms for distributions
- Heatmaps for correlations

## 🔍 Output Files

| File | Description | Format |
|------|-------------|--------|
| sales_data_analysis.csv | Full dataset with all features | CSV |
| summary_statistics.csv | Key metrics and KPIs | CSV |
| product_performance.csv | Product-level aggregations | CSV |
| sales_eda_dashboard.png | 6-subplot visualization dashboard | PNG |
| correlation_matrix.png | Correlation heatmap | PNG |

## 💡 Business Insights

The analysis provides insights on:
- Which products generate the most revenue and profit
- Which regions are performing best
- Customer retention patterns
- Seasonal sales trends
- Profit optimization opportunities
- Inventory management priorities
- Regional strategy recommendations

## 📝 Key Findings Format

The script outputs comprehensive findings including:
- Revenue distribution across products, regions, and time periods
- Profitability metrics and margins
- Customer segmentation analysis
- Regional performance rankings
- Top contributing products (top 3 contributing X% of revenue)

## 🎓 Learning Outcomes

This project demonstrates:
- Data generation and synthetic data creation
- Pandas data manipulation and aggregation
- Matplotlib and Seaborn visualization
- Statistical analysis and correlation studies
- Business intelligence and KPI calculations
- Data export and reporting

## 🛠️ Troubleshooting

### Missing packages error
```bash
pip install numpy pandas matplotlib seaborn
```

### Visualization not showing
- Ensure matplotlib backend is properly configured
- Check if running in an environment that supports GUI

### File not found error
- Ensure you're running the script from the project directory
- Output files are created in the current working directory

## 📞 Notes

- Random seed is set to 42 for reproducible results
- All dates are from 2024
- Profit margins range from 20-40% for realism
- Customer retention rate ~65% (35% new customers)

## 🎨 Styling

- Uses seaborn-darkgrid style for plots
- HUSL color palette for better visualization
- Professional formatting with titles and labels
- High-resolution output (300 DPI)

---

**Created**: January 2026  
**Purpose**: Sales Performance Analysis & EDA Learning Project  
**Status**: Complete and Ready for Analysis