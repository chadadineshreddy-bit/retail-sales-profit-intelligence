# Power BI build guide
Import data/retail_sales.csv into Power BI Desktop. Set date to Date, sales and profit to Decimal, discount to Percentage.
Create measures:
```DAX
Revenue = SUM(retail_sales[sales])
Profit = SUM(retail_sales[profit])
Margin = DIVIDE([Profit], [Revenue])
Orders = DISTINCTCOUNT(retail_sales[order_id])
```
Format Margin as percentage. Add cards for the four measures, a monthly revenue line chart, region bar chart, category profit chart and region/category slicers. Save the report as a PBIX locally. This repository does not include a finished PBIX.
