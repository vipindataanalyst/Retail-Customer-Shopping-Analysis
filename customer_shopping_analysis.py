"""
Project #10: Customer Shopping Behavior & Spend Analysis (Python / Pandas)
Libraries: pandas, numpy, matplotlib
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt


def load_and_clean_data(filepath: str) -> pd.DataFrame:
    """Load customer shopping CSV, remove duplicates, and standardize fields."""
    df = pd.read_csv(filepath)
    df.drop_duplicates(subset=["customer_id"], inplace=True)
    df["review_rating"] = df["review_rating"].fillna(df["review_rating"].median())
    df["purchase_amount"] = pd.to_numeric(df["purchase_amount"], errors="coerce")
    df.dropna(subset=["purchase_amount"], inplace=True)
    return df


def compute_shopping_kpis(df: pd.DataFrame) -> dict:
    """Calculate core retail revenue, subscription, discount, and rating KPIs."""
    total_txns = len(df)
    total_rev_lakhs = round(df["purchase_amount"].sum() / 1e5, 2)
    aov = round(df["purchase_amount"].mean(), 0)
    sub_rate = round((df["subscription_status"] == "Yes").mean() * 100, 1)
    disc_rate = round((df["discount_applied"] == "Yes").mean() * 100, 1)
    avg_rating = round(df["review_rating"].mean(), 2)

    return {
        "Total Transactions": total_txns,
        "Total Revenue (INR Lakhs)": total_rev_lakhs,
        "Average Purchase Value (INR)": aov,
        "Subscription Rate (%)": sub_rate,
        "Discount Applied Rate (%)": disc_rate,
        "Average Review Rating": avg_rating,
    }


def generate_segment_reports(df: pd.DataFrame) -> None:
    """Print revenue breakdowns by category, age group, season, and payment method."""
    for col in ["category", "age_group", "season", "payment_method", "subscription_status"]:
        summary = df.groupby(col).agg(
            Orders=("customer_id", "count"),
            Revenue_Lakhs=("purchase_amount", lambda s: round(s.sum() / 1e5, 2)),
            Avg_Spend=("purchase_amount", lambda s: round(s.mean(), 0)),
        )
        print(f"\n--- Shopping Breakdown by {col.upper()} ---")
        print(summary.sort_values("Revenue_Lakhs", ascending=False))


if __name__ == "__main__":
    print("Customer Shopping Analysis Pipeline Ready.")
    # Example usage:
    # shopping_df = load_and_clean_data("customer_shopping_behavior.csv")
    # print(compute_shopping_kpis(shopping_df))
    # generate_segment_reports(shopping_df)
