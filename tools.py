import pandas as pd
from datetime import datetime

products_data = [
    {
        "product_id": "P0004",
        "title": "Lumiere Style 4",
        "vendor": "Lumiere",
        "price": 120,
        "tags": "modest,lace,cocktail",
        "stock_per_size": {"8": 5, "6": 11, "14": 20},
        "is_sale": True,
        "is_clearance": False,
        "bestseller_score": 90
    },
    {
        "product_id": "P0042",
        "title": "Nocturne Style 42",
        "vendor": "Nocturne",
        "price": 330,
        "tags": "flowy,lace,modest",
        "stock_per_size": {"8": 7, "10": 15},
        "is_sale": True,
        "is_clearance": False,
        "bestseller_score": 96
    },
    {
        "product_id": "P0069",
        "title": "Lumiere Style 69",
        "vendor": "Lumiere",
        "price": 111,
        "tags": "modest,cocktail,evening",
        "stock_per_size": {"8": 20, "2": 20},
        "is_sale": True,
        "is_clearance": False,
        "bestseller_score": 27
    }
]

orders_data = [
    {
        "order_id": 1043,
        "order_date": "2026-04-15",
        "product_id": "P0004",
        "size": 8
    }
]

products_df = pd.DataFrame(products_data)
orders_df = pd.DataFrame(orders_data)


def search_products(filters):
    results = products_df.copy()

    if "max_price" in filters:
        results = results[results["price"] <= filters["max_price"]]

    if "tags" in filters:
        for tag in filters["tags"]:
            results = results[
                results["tags"].str.contains(tag, case=False)
            ]

    if "size" in filters:
        size = str(filters["size"])
        results = results[
            results["stock_per_size"].apply(
                lambda x: x.get(size, 0) > 0
            )
        ]

    if filters.get("sale_only"):
        results = results[results["is_sale"] == True]

    return results.sort_values(
        by="bestseller_score",
        ascending=False
    ).head(3).to_dict(orient="records")


def get_product(product_id):
    result = products_df[
        products_df["product_id"] == product_id
    ]

    if result.empty:
        return "Product not found"

    return result.iloc[0].to_dict()


def get_order(order_id):
    result = orders_df[
        orders_df["order_id"] == order_id
    ]

    if result.empty:
        return "Order not found"

    return result.iloc[0].to_dict()


def evaluate_return(order_id):
    order = get_order(order_id)

    if isinstance(order, str):
        return order

    days = (
        datetime.now() -
        datetime.strptime(order["order_date"], "%Y-%m-%d")
    ).days

    if days <= 14:
        return "Eligible for return"

    return "Return window expired"