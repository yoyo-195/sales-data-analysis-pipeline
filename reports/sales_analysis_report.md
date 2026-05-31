# Sales Data Analysis Report — 2025

## Executive Summary

- Cleaned dataset contains **5,000 rows** after deduplication and data quality checks.
- Highest revenue category: **Electronics** with **770,370.79** net sales.
- Highest revenue region: **Cairo** with **234,784.55** net sales.
- Best month: **Dec** with **136,319.03** net sales.

## Data Preparation

The pipeline handled missing values, converted date and numeric fields, removed duplicate records, and engineered business-ready features such as gross sales, discount value, net sales, month, quarter, weekday, and customer age group.

## Business Interpretation

Category and regional summaries help stakeholders identify high-performing product groups and markets. Monthly trends reveal seasonality, while heatmaps show where specific categories perform strongest.

## Generated Visuals

- `reports/figures/revenue_by_category.png`
- `reports/figures/monthly_revenue_trend.png`
- `reports/figures/region_category_heatmap.png`
- `reports/figures/correlation_matrix.png`

## Excel Workbook

Structured summaries were exported to `reports/sales_analysis_summary.xlsx` using `openpyxl`.
