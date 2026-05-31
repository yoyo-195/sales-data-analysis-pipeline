"""
Sales Data Analysis Pipeline
Python · Pandas · NumPy · Matplotlib · Seaborn · openpyxl

Run from the project root:
    python src/sales_pipeline.py
"""
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

PROJECT_ROOT = Path(__file__).resolve().parents[1]
DATA_PATH = PROJECT_ROOT / "data" / "raw" / "retail_sales_2025_raw.csv"
PROCESSED_DIR = PROJECT_ROOT / "data" / "processed"
REPORT_DIR = PROJECT_ROOT / "reports"
FIGURE_DIR = REPORT_DIR / "figures"

PROCESSED_DIR.mkdir(parents=True, exist_ok=True)
REPORT_DIR.mkdir(parents=True, exist_ok=True)
FIGURE_DIR.mkdir(parents=True, exist_ok=True)

sns.set_theme(style="whitegrid")


def load_data(path=DATA_PATH):
    """Load raw retail sales data."""
    return pd.read_csv(path)


def clean_data(df):
    """Clean data, handle missing values, remove duplicates, and engineer features."""
    df = df.copy()
    before_rows = len(df)
    missing_before = int(df.isna().sum().sum())

    df.columns = [c.strip().replace(" ", "_") for c in df.columns]
    df["Order_Date"] = pd.to_datetime(df["Order_Date"], errors="coerce")

    numeric_cols = ["Customer_Age", "Quantity", "Unit_Price", "Discount", "Sales_Amount"]
    for col in numeric_cols:
        df[col] = pd.to_numeric(df[col], errors="coerce")

    df["Region"] = df["Region"].fillna("Unknown")
    df["Customer_Age"] = df["Customer_Age"].fillna(df["Customer_Age"].median())
    df["Unit_Price"] = df.groupby("Category")["Unit_Price"].transform(lambda s: s.fillna(s.median()))

    df = df.drop_duplicates()

    df["Gross_Sales"] = df["Quantity"] * df["Unit_Price"]
    df["Discount_Value"] = df["Gross_Sales"] * df["Discount"]
    df["Net_Sales"] = df["Gross_Sales"] - df["Discount_Value"]

    df["Year"] = df["Order_Date"].dt.year
    df["Month"] = df["Order_Date"].dt.month
    df["Month_Name"] = df["Order_Date"].dt.strftime("%b")
    df["Quarter"] = df["Order_Date"].dt.quarter
    df["Day_Name"] = df["Order_Date"].dt.day_name()
    df["Age_Group"] = pd.cut(
        df["Customer_Age"],
        bins=[17, 24, 34, 44, 54, 65],
        labels=["18-24", "25-34", "35-44", "45-54", "55-65"]
    )

    cleaning_log = pd.DataFrame({
        "Metric": [
            "Rows before cleaning",
            "Rows after cleaning",
            "Duplicates removed",
            "Missing values before cleaning",
            "Missing values after cleaning"
        ],
        "Value": [before_rows, len(df), before_rows - len(df), missing_before, int(df.isna().sum().sum())]
    })
    return df, cleaning_log


def build_summaries(df):
    """Create stakeholder-ready business summaries."""
    monthly = df.groupby(["Month", "Month_Name"], as_index=False).agg(
        Revenue=("Net_Sales", "sum"), Orders=("Order_ID", "nunique"), Units=("Quantity", "sum")
    ).sort_values("Month")

    category = df.groupby("Category", as_index=False).agg(
        Revenue=("Net_Sales", "sum"), Units=("Quantity", "sum"), Avg_Order_Value=("Net_Sales", "mean")
    ).sort_values("Revenue", ascending=False)

    region = df.groupby("Region", as_index=False).agg(
        Revenue=("Net_Sales", "sum"), Orders=("Order_ID", "nunique")
    ).sort_values("Revenue", ascending=False)

    channel = df.groupby("Channel", as_index=False).agg(
        Revenue=("Net_Sales", "sum"), Orders=("Order_ID", "nunique")
    ).sort_values("Revenue", ascending=False)

    corr = df[["Customer_Age", "Quantity", "Unit_Price", "Discount", "Gross_Sales", "Net_Sales"]].corr()
    return monthly, category, region, channel, corr


def save_excel(clean_df, cleaning_log, monthly, category, region, channel, corr):
    """Export cleaned data and summaries to a multi-sheet Excel workbook."""
    excel_path = REPORT_DIR / "sales_analysis_summary.xlsx"
    with pd.ExcelWriter(excel_path, engine="openpyxl") as writer:
        clean_df.to_excel(writer, sheet_name="Cleaned_Data", index=False)
        cleaning_log.to_excel(writer, sheet_name="Cleaning_Log", index=False)
        monthly.to_excel(writer, sheet_name="Monthly_Summary", index=False)
        category.to_excel(writer, sheet_name="Category_Summary", index=False)
        region.to_excel(writer, sheet_name="Region_Summary", index=False)
        channel.to_excel(writer, sheet_name="Channel_Summary", index=False)
        corr.to_excel(writer, sheet_name="Correlation_Matrix")
    return excel_path


def create_visuals(df, monthly, category, corr):
    """Generate business visualizations and save them as PNG files."""
    plt.figure(figsize=(10, 5))
    sns.barplot(data=category, x="Revenue", y="Category", color="steelblue")
    plt.title("Revenue by Product Category")
    plt.xlabel("Revenue")
    plt.ylabel("Category")
    plt.tight_layout()
    plt.savefig(FIGURE_DIR / "revenue_by_category.png", dpi=150)
    plt.close()

    plt.figure(figsize=(10, 5))
    sns.lineplot(data=monthly, x="Month_Name", y="Revenue", marker="o", color="steelblue")
    plt.title("Monthly Revenue Trend")
    plt.xlabel("Month")
    plt.ylabel("Revenue")
    plt.tight_layout()
    plt.savefig(FIGURE_DIR / "monthly_revenue_trend.png", dpi=150)
    plt.close()

    pivot = df.pivot_table(values="Net_Sales", index="Region", columns="Category", aggfunc="sum")
    plt.figure(figsize=(11, 6))
    sns.heatmap(pivot, annot=True, fmt=".0f", cmap="YlGnBu")
    plt.title("Revenue Heatmap: Region vs Category")
    plt.tight_layout()
    plt.savefig(FIGURE_DIR / "region_category_heatmap.png", dpi=150)
    plt.close()

    plt.figure(figsize=(8, 6))
    sns.heatmap(corr, annot=True, cmap="coolwarm", vmin=-1, vmax=1)
    plt.title("Correlation Matrix")
    plt.tight_layout()
    plt.savefig(FIGURE_DIR / "correlation_matrix.png", dpi=150)
    plt.close()


def write_markdown_report(df, monthly, category, region):
    """Create a short business report for non-technical readers."""
    top_category = category.iloc[0]
    top_region = region.iloc[0]
    best_month = monthly.loc[monthly["Revenue"].idxmax()]

    report = f"""# Sales Data Analysis Report — 2025

## Executive Summary

- Cleaned dataset contains **{len(df):,} rows** after deduplication and data quality checks.
- Highest revenue category: **{top_category['Category']}** with **{top_category['Revenue']:,.2f}** net sales.
- Highest revenue region: **{top_region['Region']}** with **{top_region['Revenue']:,.2f}** net sales.
- Best month: **{best_month['Month_Name']}** with **{best_month['Revenue']:,.2f}** net sales.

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
"""
    path = REPORT_DIR / "sales_analysis_report.md"
    path.write_text(report, encoding="utf-8")
    return path


def main():
    raw = load_data()
    clean_df, cleaning_log = clean_data(raw)
    monthly, category, region, channel, corr = build_summaries(clean_df)

    clean_df.to_csv(PROCESSED_DIR / "cleaned_sales_data.csv", index=False)
    save_excel(clean_df, cleaning_log, monthly, category, region, channel, corr)
    create_visuals(clean_df, monthly, category, corr)
    write_markdown_report(clean_df, monthly, category, region)

    print("Pipeline completed successfully.")
    print(f"Cleaned data: {PROCESSED_DIR / 'cleaned_sales_data.csv'}")
    print(f"Excel report: {REPORT_DIR / 'sales_analysis_summary.xlsx'}")
    print(f"Figures: {FIGURE_DIR}")


if __name__ == "__main__":
    main()
