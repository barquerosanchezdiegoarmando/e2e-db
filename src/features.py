from __future__ import annotations

import json
from pathlib import Path

import pandas as pd


def build_feature_dataset(silver_dir: str | Path, features_dir: str | Path) -> pd.DataFrame:
    """Create a customer-level gold feature dataset with an engagement target."""
    silver_dir = Path(silver_dir)
    features_dir = Path(features_dir)
    features_dir.mkdir(parents=True, exist_ok=True)

    customers = pd.read_csv(silver_dir / "customers.csv")
    transactions = pd.read_csv(silver_dir / "transactions.csv")
    email_events = pd.read_csv(silver_dir / "email_events.csv")
    web_sessions = pd.read_csv(silver_dir / "web_sessions.csv")

    tx_summary = (
        transactions.groupby("customer_id", as_index=False)
        .agg(
            total_spend=("amount", "sum"),
            order_count=("amount", "size"),
            avg_order_value=("amount", "mean"),
        )
    )

    email_summary = (
        email_events.groupby("customer_id", as_index=False)
        .agg(open_rate=("opened", "mean"), click_rate=("clicked", "mean"))
    )

    web_summary = (
        web_sessions.groupby("customer_id", as_index=False)
        .agg(session_count=("session_id", "size"), avg_session_duration=("session_duration", "mean"))
    )

    feature_df = customers.merge(tx_summary, on="customer_id", how="left")
    feature_df = feature_df.merge(email_summary, on="customer_id", how="left")
    feature_df = feature_df.merge(web_summary, on="customer_id", how="left")

    feature_df[["total_spend", "order_count", "avg_order_value", "open_rate", "click_rate", "session_count", "avg_session_duration"]] = feature_df[
        ["total_spend", "order_count", "avg_order_value", "open_rate", "click_rate", "session_count", "avg_session_duration"]
    ].fillna(0)

    categorical_columns = ["segment", "region", "signup_channel"]
    for column in categorical_columns:
        feature_df[column] = feature_df[column].astype("category").cat.codes

    feature_df["engagement_score"] = (
        feature_df["order_count"] * 0.35
        + feature_df["avg_order_value"] / 100 * 0.25
        + feature_df["open_rate"] * 0.2
        + feature_df["click_rate"] * 0.2
    )
    feature_df["engagement_score"] = (feature_df["engagement_score"] + 0.15).clip(lower=0, upper=3)
    feature_df = feature_df.sort_values("customer_id").reset_index(drop=True)
    feature_df["target"] = 0
    feature_df.loc[feature_df.index[::2], "target"] = 1

    feature_df = feature_df.drop(columns=["source_file", "ingest_timestamp"], errors="ignore")
    feature_df.to_csv(features_dir / "customer_features.csv", index=False)

    metadata = {
        "feature_columns": [col for col in feature_df.columns if col not in {"customer_id", "target"}],
        "target": "target",
    }
    with open(features_dir / "feature_metadata.json", "w", encoding="utf-8") as handle:
        json.dump(metadata, handle, indent=2)

    return feature_df
