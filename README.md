# sales-performance-analytics
Business sales analysis of Superstore data (2015-2018): revenue trends, top products, categories and regional performance, with an interactive dashboard, built with Python and HTML/JavaScript.
# Business Sales Performance Analytics
Future Interns, Data Science & Analytics, Task 1 (2026)

## Objective
Analyze Superstore sales data to find revenue trends, top products, high-value categories and regional performance.

## Live dashboard
https://dharani-devx.github.io/sales-performance-analytics/

## Tools
Python (pandas) for cleaning and analysis, HTML/JavaScript for the interactive dashboard.

## Data cleaning
- Converted dates (dd/mm/yyyy) to proper date format
- Removed 1 duplicate row (9,800 rows to 9,799)
- Filled 11 missing postal codes (all Burlington, Vermont)
- Added Year, Month, Quarter, Year-Month and Shipping Days columns

## Key insights
- Total revenue $2.26M, 4,922 orders, 793 customers, average order value $459
- Revenue fell 4% in 2016, then grew 31% in 2017 and 20% in 2018
- September, November and December bring 43% of all revenue
- Technology is the top category (36.6%); Office Supplies has the most order lines but the smallest sales
- West and East bring 61% of revenue; South is weakest at 17%
- Top product: Canon imageCLASS 2200 Advanced Copier ($61.6K)

## Recommendations
- Prepare stock and campaigns before September to catch the Q4 peak
- Promote high-value Technology products such as copiers and phones
- Run local marketing in the South and in weak states like the Dakotas and Wyoming
- Use offers in January and February to lift slow months

## Limitation
The dataset has no profit column, so the analysis is revenue-based.

## Files
- `train.csv`: raw data
- `cleaned_data.csv`: cleaned data
- `clean_data.py`: cleaning script (keep it in the same folder as train.csv)
- `index.html`: interactive dashboard
