CREATE TABLE retail_sales (
order_id INT PRIMARY KEY, date DATE, region VARCHAR(30), category VARCHAR(40),
product VARCHAR(40), sales DECIMAL(12,2), profit DECIMAL(12,2), discount DECIMAL(4,2)
);
-- Import data/retail_sales.csv into retail_sales before running the queries.
SELECT COUNT(*) AS orders, SUM(sales) AS revenue, SUM(profit) AS profit,
100 * SUM(profit)/NULLIF(SUM(sales),0) AS margin_pct FROM retail_sales;
SELECT region, SUM(sales) AS revenue, SUM(profit) AS profit
FROM retail_sales GROUP BY region ORDER BY revenue DESC;
SELECT category, product, SUM(sales) AS revenue, SUM(profit) AS profit
FROM retail_sales GROUP BY category, product ORDER BY profit DESC;
SELECT DATE_FORMAT(date,'%Y-%m') AS month, SUM(sales) AS revenue
FROM retail_sales GROUP BY month ORDER BY month;
SELECT discount, COUNT(*) AS orders, AVG(profit) AS avg_profit
FROM retail_sales GROUP BY discount ORDER BY discount;
