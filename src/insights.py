from __future__ import annotations

from pathlib import Path

import pandas as pd


def generate_marketing_insights(feature_df: pd.DataFrame, output_dir: str | Path | None = None) -> pd.DataFrame:
    """Generate simple business-facing marketing insights from model features and target."""
    if output_dir is None:
        output_dir = Path("data/insights")
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    insights = feature_df.copy()
    insights["risk_level"] = "stable"
    insights.loc[insights["target"] == 1, "risk_level"] = "high_risk"
    insights.loc[(insights["target"] == 0) & (insights["order_count"] < 2), "risk_level"] = "growth_opportunity"

    insights = insights[["customer_id", "risk_level", "segment", "order_count", "avg_order_value", "open_rate", "click_rate", "engagement_score"]].copy()
    insights = insights.sort_values(["risk_level", "engagement_score"], ascending=[False, True]).reset_index(drop=True)

    output_path = output_dir / "marketing_insights.csv"
    insights.to_csv(output_path, index=False)

    return insights
