
import pandas as pd
import numpy as np
from olist.seller import Seller


class CEOSeller(Seller):

    def __init__(self, data):
        self.data = data

    def get_delivered_items(self):

        orders = self.data["orders"]
        items = self.data["order_items"]

        delivered = orders.loc[
            orders["order_status"] == "delivered",
            ["order_id"]
        ]

        return items.merge(
            delivered,
            on="order_id",
            how="inner",
            validate="many_to_one"
        )

    def get_review_score(self):

        reviews = self.data["order_reviews"].copy()

        cost_mapping = {
            1: 100,
            2: 50,
            3: 40,
            4: 0,
            5: 0
        }

        reviews = (
            reviews.sort_values("review_answer_timestamp")
            .drop_duplicates("order_id", keep="last")
        )

        reviews["cost_of_reviews"] = (
            reviews["review_score"].map(cost_mapping)
        )

        items = self.get_delivered_items()

        order_sellers = items[
            ["order_id", "seller_id"]
        ].drop_duplicates()

        order_sellers = order_sellers.merge(
            reviews[["order_id", "cost_of_reviews"]],
            on="order_id",
            how="left",
            validate="many_to_one"
        )

        order_sellers["cost_of_reviews"] = (
            order_sellers["cost_of_reviews"].fillna(0)
        )

        seller_count = (
            order_sellers.groupby("order_id")["seller_id"]
            .transform("nunique")
        )

        order_sellers["cost_of_reviews"] /= seller_count

        return (
            order_sellers.groupby("seller_id", as_index=False)
            ["cost_of_reviews"].sum()
        )

    def get_training_data(self):

        items = self.get_delivered_items()

        sales = items.groupby("seller_id", as_index=False).agg(
            sales=("price", "sum"),
            quantity=("order_item_id", "size"),
            n_orders=("order_id", "nunique")
        )

        active = self.get_active_dates().reset_index()

        reviews = self.get_review_score()

        sellers = self.get_seller_features()

        sellers = sellers.merge(
            sales, on="seller_id", how="left"
        )

        sellers = sellers.merge(
            active, on="seller_id", how="left"
        )

        sellers = sellers.merge(
            reviews, on="seller_id", how="left"
        )

        columns = [
            "sales", "quantity", "n_orders",
            "months_on_olist", "cost_of_reviews"
        ]

        sellers[columns] = sellers[columns].fillna(0)

        sellers["sales_revenue"] = sellers["sales"] * 0.10

        sellers["subscription_revenue"] = (
            sellers["months_on_olist"] * 80
        )

        sellers["revenues"] = (
            sellers["sales_revenue"]
            + sellers["subscription_revenue"]
        )

        sellers["profits"] = (
            sellers["revenues"]
            - sellers["cost_of_reviews"]
        )

        return sellers
