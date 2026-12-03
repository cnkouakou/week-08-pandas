import numpy as np
import pandas as pd
import pytest

from clean_data import (
    clean_sales,
    merge_customers_orders,
    monthly_revenue,
    top_products,
)


def messy_sales():
    return pd.DataFrame(
        {
            "product": [" Apple ", "APPLE", "banana", "banana", "Cherry", "plum"],
            "price": ["10", "10", 5, 5, None, "not-a-price"],
            "quantity": [2, 3, 1, 1, 4, 2],
            "date": [
                "2026-01-05",
                "2026-01-20",
                "2026-02-02",
                "2026-02-02",  # exact duplicate of the row above
                "2026-02-10",
                "2026-03-01",
            ],
        }
    )


# --- clean_sales ----------------------------------------------------------

def test_clean_sales_drops_duplicates_and_bad_prices():
    cleaned = clean_sales(messy_sales())
    # Duplicate banana row removed; cherry (no price) and plum
    # (non-numeric price) dropped -> 3 rows remain.
    assert len(cleaned) == 3


def test_clean_sales_normalizes_product_names():
    cleaned = clean_sales(messy_sales())
    assert set(cleaned["product"]) == {"apple", "banana"}
    assert cleaned["product"].iloc[0] == "apple"


def test_clean_sales_coerces_numeric_types():
    cleaned = clean_sales(messy_sales())
    assert pd.api.types.is_numeric_dtype(cleaned["price"])
    assert pd.api.types.is_numeric_dtype(cleaned["quantity"])
    assert cleaned["price"].iloc[0] == pytest.approx(10.0)


def test_clean_sales_fills_missing_quantity_with_zero():
    df = pd.DataFrame(
        {"product": ["apple"], "price": [10.0], "quantity": [np.nan]}
    )
    cleaned = clean_sales(df)
    assert cleaned["quantity"].iloc[0] == 0


def test_clean_sales_does_not_modify_input():
    df = messy_sales()
    original_products = df["product"].tolist()
    clean_sales(df)
    assert df["product"].tolist() == original_products
    assert len(df) == 6


def test_clean_sales_without_product_column():
    df = pd.DataFrame({"price": ["3.5", None], "quantity": [1, 2]})
    cleaned = clean_sales(df)
    assert len(cleaned) == 1
    assert cleaned["price"].iloc[0] == pytest.approx(3.5)


# --- top_products ---------------------------------------------------------

def test_top_products_sums_and_sorts():
    df = pd.DataFrame(
        {
            "product": ["apple", "apple", "banana", "cherry"],
            "price": [10.0, 10.0, 5.0, 100.0],
            "quantity": [2, 1, 4, 1],
        }
    )
    result = top_products(df)
    assert list(result.columns) == ["product", "revenue"]
    assert result["product"].tolist() == ["cherry", "apple", "banana"]
    assert result["revenue"].tolist() == [100.0, 30.0, 20.0]


def test_top_products_respects_n():
    df = pd.DataFrame(
        {
            "product": ["a", "b", "c"],
            "price": [1.0, 2.0, 3.0],
            "quantity": [1, 1, 1],
        }
    )
    result = top_products(df, n=2)
    assert len(result) == 2
    assert result["product"].tolist() == ["c", "b"]


# --- monthly_revenue ------------------------------------------------------

def test_monthly_revenue_groups_by_month():
    df = pd.DataFrame(
        {
            "product": ["apple", "apple", "banana"],
            "price": [10.0, 10.0, 5.0],
            "quantity": [2, 1, 4],
            "date": ["2026-01-05", "2026-01-20", "2026-02-02"],
        }
    )
    result = monthly_revenue(df)
    assert result.loc[pd.Period("2026-01", freq="M")] == pytest.approx(30.0)
    assert result.loc[pd.Period("2026-02", freq="M")] == pytest.approx(20.0)
    assert result.name == "revenue"
    assert result.index.name == "month"


def test_monthly_revenue_sorted_by_month():
    df = pd.DataFrame(
        {
            "product": ["apple", "apple"],
            "price": [10.0, 10.0],
            "quantity": [1, 1],
            "date": ["2026-03-01", "2026-01-01"],
        }
    )
    result = monthly_revenue(df)
    assert list(result.index) == [
        pd.Period("2026-01", freq="M"),
        pd.Period("2026-03", freq="M"),
    ]


# --- merge_customers_orders -----------------------------------------------

def test_merge_customers_orders_inner_join():
    customers = pd.DataFrame(
        {"customer_id": [1, 2, 3], "name": ["Ana", "Ben", "Cid"]}
    )
    orders = pd.DataFrame(
        {"customer_id": [1, 1, 2, 99], "amount": [50.0, 20.0, 30.0, 999.0]}
    )
    merged = merge_customers_orders(customers, orders)
    # Customer 3 has no orders and order 99 has no customer: both excluded.
    assert len(merged) == 3
    assert set(merged["customer_id"]) == {1, 2}
    assert "name" in merged.columns and "amount" in merged.columns


def test_merge_customers_orders_keeps_order_rows():
    customers = pd.DataFrame({"customer_id": [1], "name": ["Ana"]})
    orders = pd.DataFrame({"customer_id": [1, 1], "amount": [10.0, 15.0]})
    merged = merge_customers_orders(customers, orders)
    assert merged["amount"].tolist() == [10.0, 15.0]
