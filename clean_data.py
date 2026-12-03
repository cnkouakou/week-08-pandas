"""Week 8: cleaning and summarising sales data with pandas.

Fill in each function body. Do not change the function names or signatures.
Run the self-checks with:  python -m pytest
"""

import pandas as pd


def clean_sales(df):
    """Clean a messy sales DataFrame and return the cleaned copy.

    Rules, applied in this order (keep them simple and deterministic):
    1. Work on a copy; do not modify the caller's DataFrame.
    2. Drop exact duplicate rows.
    3. If a "product" column is present, strip surrounding whitespace
       from its values and lowercase them (so " Apple " and "APPLE"
       both become "apple").
    4. Coerce the "price" and "quantity" columns to numeric
       (non-numeric values become NaN).
    5. Drop rows where "price" is missing.
    6. Fill missing "quantity" values with 0.
    7. Reset the index before returning.
    """
    raise NotImplementedError("TODO: implement clean_sales")


def top_products(df, n=10):
    """Return the top ``n`` products by revenue as a DataFrame.

    Revenue for a row is price * quantity. Group by "product", sum the
    revenue, and return a DataFrame with columns "product" and
    "revenue", sorted by revenue descending, with at most ``n`` rows
    and a fresh 0..k-1 index.
    """
    raise NotImplementedError("TODO: implement top_products")


def monthly_revenue(df):
    """Return total revenue per month as a Series.

    Parse the "date" column as dates, group by calendar month
    (a pandas Period with freq "M"), and sum price * quantity.
    The Series is named "revenue", its index is named "month", and it
    is sorted by month ascending.
    """
    raise NotImplementedError("TODO: implement monthly_revenue")


def merge_customers_orders(customers, orders):
    """Merge the customers and orders tables on "customer_id".

    Use an inner join (only customers with at least one order, and only
    orders whose customer exists, appear in the result).
    """
    raise NotImplementedError("TODO: implement merge_customers_orders")
