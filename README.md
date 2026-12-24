# RetailIQ — Sales & Profit Intelligence

An end-to-end retail analytics portfolio project using Python, MySQL and an interactive HTML dashboard. All data is synthetic, not real business results.

## Run locally
1. From the repository root run `python python/analyze.py`.
2. Run `python -m http.server 8000` and open http://localhost:8000/ .
3. To regenerate the included dataset, run `python python/generate.py` (fixed seed).

## Project files
- data/retail_sales.csv: 2,500 synthetic single-line orders.
- python/: data generation and analysis.
- sql/analysis.sql: MySQL table and business queries.
- index.html: interactive dashboard with region, category and year filters.
- dashboard.md: Power BI build guide and DAX measures.

## Business questions
Which regions and categories drive revenue and profit? How do sales change over time? How does profitability vary with discounts?

## Limitations
Synthetic data, illustrative USD amounts. Discount comparisons are descriptive, not causal. Power BI guide is included, not a completed PBIX.

## Dashboard features
- Region, category and year filters, reset and filtered CSV export.
- Revenue, profit, margin, order count, average order value and loss-making orders.
- Monthly revenue, latest month-over-month growth, product ranking and discount margin.
- Dynamic business insights and a table of the largest losses (up to 20).

Growth compares the latest month present with the previous calendar month; it is unavailable if the prior month is missing. Margin is total profit divided by total sales. The dashboard uses the included synthetic CSV and requires HTTP hosting.

## Deployment
GitHub Pages can serve the static site from main / root. If using the included custom Pages workflow instead, set Pages source to GitHub Actions. Use only one publishing method.

## Transaction explorer
Search orders, products, regions and categories; sort by date, sales or profit; and browse 15 rows per page. Additional product and discount filters apply to the dashboard and CSV export. Search and sort affect the explorer only.
