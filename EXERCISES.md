# Week 8: Data Processing with pandas

Real data is messy. This week you clean it, then answer questions with it.

## What to write where

Write all your code in `clean_data.py`. The function signatures and the exact cleaning rules are in the docstrings — follow them exactly, and don't rename anything.

- `clean_sales(df)` — clean a messy sales DataFrame
- `top_products(df, n=10)` — best sellers by revenue
- `monthly_revenue(df)` — revenue per month
- `merge_customers_orders(customers, orders)` — join two tables

## The tasks

1. **Clean a messy sales dataset.** `clean_sales` applies the rules in its docstring, in order: drop exact duplicate rows; tidy the `product` column (strip spaces, lowercase); coerce `price` and `quantity` to numbers; drop rows with no price; fill missing quantities with 0.
2. **Top 10 products and monthly revenue.** On the *cleaned* data: `top_products` groups by product, sums revenue (`price * quantity`), and returns the top `n` products, highest first. `monthly_revenue` groups by the month of the `date` column and returns total revenue per month.
3. **Merge customers and orders.** `merge_customers_orders` joins the customers table and the orders table on `customer_id`.
4. **Write cleaned data to a new CSV.** In your notebook (below), load a messy sales CSV, run it through `clean_sales`, and save the result with `df.to_csv("sales_clean.csv", index=False)`.

## Deliverable

A reusable `clean_data.py` (this file, finished) plus an analysis notebook that loads a messy sales dataset, cleans it, saves the cleaned CSV, and shows the top 10 products and the monthly revenue.

## Run the self-check tests

```bash
pip install -r requirements.txt
python -m pytest
```

All tests should pass before you submit. The tests build small messy DataFrames in memory, so you can see exactly what "clean" means for each rule.

## Submission

Push your repository to GitHub, check the Actions tab shows a green run, and paste your repository link as your submission in Google Classroom.
