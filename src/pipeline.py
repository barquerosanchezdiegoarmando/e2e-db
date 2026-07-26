from __future__ import annotations

from pathlib import Path

from src.data_generation import generate_synthetic_data
from src.features import build_feature_dataset
from src.ingestion import ingest_to_bronze
from src.train import train_model
from src.transform import build_silver_tables
from src.insights import generate_marketing_insights

def run_pipeline(base_dir: str | Path | None = None) -> dict[str, object]:
    """Run the full MVP marketing insight workflow."""
    if base_dir is None:
        base_dir = Path("data")
    base_dir = Path(base_dir)

    base_dir = base_dir.resolve()
    raw_dir = base_dir / "raw"
    bronze_dir = base_dir / "bronze"
    silver_dir = base_dir / "silver"
    features_dir = base_dir / "features"
    model_dir = base_dir / "model"

    #generate_synthetic_data(output_dir=raw_dir, seed=11)
    #ingest_to_bronze(raw_dir, bronze_dir)
    #build_silver_tables(bronze_dir, silver_dir)
    features_df = build_feature_dataset(silver_dir, features_dir)
    metrics = train_model(features_df, model_dir=model_dir, experiment_name="marketing-engagement 2")
    insights = generate_marketing_insights(feature_df, output_dir=insights_dir)

    return {
        "features_path": str(features_dir / "customer_features.csv"),
        "model_path": str(model_dir / "model.joblib"),
        "metrics": metrics,
    }
