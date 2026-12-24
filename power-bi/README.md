# RetailIQ Power BI report pack

This is a Power BI build pack, not a finished PBIX file. Build and save the report in Power BI Desktop.

## Setup
1. Get Data > Text/CSV > data/retail_sales.csv. Name the query retail_sales.
2. Set date to Date, order_id to Whole Number, sales and profit to Fixed Decimal Number, discount to Decimal Number (0.1 = 10%). Set region, category, product to Text. Close & Apply.
3. Create the Calendar calculated table from measures.dax, then relate Calendar[Date] to retail_sales[date], one-to-many, single direction. Mark as date table. Sort Month by Month Number.
4. Create each measure individually using New measure. Format percentages and USD currency as indicated.
5. View > Themes > Browse for themes > RetailIQ-theme.json. Set page background to #101827 if necessary.
6. Use a 16:9 canvas. Add slicers for Calendar[Year], retail_sales[region], retail_sales[category], and retail_sales[product]. Sync slicers across pages.

## Page 1: Executive Overview
Top: cards for Total Revenue, Total Profit, Profit Margin, Total Orders, MoM Revenue Growth.
Middle: line chart with Calendar[Year Month] on X and Total Revenue on Y; clustered bar chart with region and Total Revenue.
Bottom: clustered column chart with category and Total Profit; table of top 5 products by Total Revenue.
Use a visual-level Top N filter for the product table.

## Page 2: Sales Analysis
Cards: Total Revenue, Average Order Value, Total Revenue YTD.
Line chart: Calendar[Year Month], Total Revenue.
Bar chart: product, Total Revenue, sorted descending.
Treemap: category, Total Revenue.
Matrix: category and product rows; Total Revenue and Total Orders values.

## Page 3: Profitability
Cards: Total Profit, Profit Margin, Loss Orders, Loss Order Rate.
Scatter: sales X, profit Y, order_id as detail (do not summarize), discount as tooltip.
Column chart: discount axis, Profit Margin value; format discount as percentage.
Bar: product, Total Profit, sorted ascending to reveal weak products.
Table: order_id, date, region, product, sales, profit; visual filter profit < 0.

## Page 4: Regional Analysis
Bar: region and Total Revenue.
Matrix: region rows, category columns, Total Profit and Profit Margin values.
Line: Calendar[Year Month], Total Revenue, region legend.
Use conditional formatting on profit margin.

## Page 5: Transaction Explorer
Table: order_id, date, region, category, product, sales, profit, discount.
Add slicers and conditional formatting for negative profit.
Enable drillthrough on region or product from relevant pages.

## Design and validation
Use teal for revenue, blue for comparisons and red for losses. Keep chart titles clear, units consistent and avoid overcrowding.
Validate total orders, sales and profit against the CSV and Python analysis. Check slicer interactions and month growth across year boundaries. Growth is blank when prior month revenue is unavailable.
All data is synthetic. Discount/profit comparisons are descriptive, not causal.
Save the report as RetailIQ.pbix and add screenshots to the repository after building it.
