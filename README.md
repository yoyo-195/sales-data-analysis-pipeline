# Sales Data Analysis Pipeline — 2025

A GitHub-ready end-to-end exploratory data analysis project for a 5,000-row retail sales dataset.

The pipeline cleans raw sales data, engineers business features, creates stakeholder-ready summaries, exports an Excel report, and generates visualizations.

## Project Highlights

- Built an end-to-end EDA pipeline using **Python**, **Pandas**, **NumPy**, **Matplotlib**, **Seaborn**, and **openpyxl**.
- Cleaned a retail dataset by handling null values, converting data types, removing duplicates, and recalculating sales metrics.
- Engineered features including month, quarter, weekday, age group, gross sales, discount value, and net sales.
- Automated Excel report generation with multiple structured sheets.
- Created business visualizations for category revenue, monthly trends, regional/category heatmaps, and correlation analysis.
- Included a Jupyter Notebook for interactive exploration and a Python script for one-command reproducibility.

## Repository Structure

```text
sales-data-analysis-pipeline/
├── data/
│   ├── raw/
│   │   └── retail_sales_2025_raw.csv
│   └── processed/
│       └── cleaned_sales_data.csv
├── notebooks/
│   └── sales_analysis_pipeline.ipynb
├── reports/
│   ├── figures/
│   │   ├── revenue_by_category.png
│   │   ├── monthly_revenue_trend.png
│   │   ├── region_category_heatmap.png
│   │   └── correlation_matrix.png
│   ├── sales_analysis_report.md
│   └── sales_analysis_summary.xlsx
├── src/
│   └── sales_pipeline.py
├── .gitignore
├── LICENSE
├── README.md
└── requirements.txt
```

## Visual Examples

### Revenue by Product Category

![Revenue by Product Category](reports/figures/revenue_by_category.png)

### Monthly Revenue Trend

![Monthly Revenue Trend](reports/figures/monthly_revenue_trend.png)

### Region and Category Revenue Heatmap

![Region Category Heatmap](reports/figures/region_category_heatmap.png)

### Correlation Matrix

![Correlation Matrix](reports/figures/correlation_matrix.png)


The script generates:

- `data/processed/cleaned_sales_data.csv`
- `reports/sales_analysis_summary.xlsx`
- `reports/sales_analysis_report.md`
- PNG charts inside `reports/figures/`

## Excel Report Sheets

The generated Excel workbook includes:

- `Cleaned_Data`
- `Cleaning_Log`
- `Monthly_Summary`
- `Category_Summary`
- `Region_Summary`
- `Channel_Summary`
- `Correlation_Matrix`

## Tools Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- openpyxl
- Jupyter Notebook
