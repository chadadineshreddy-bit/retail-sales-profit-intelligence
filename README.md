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
