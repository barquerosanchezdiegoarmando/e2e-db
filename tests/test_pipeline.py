from pathlib import Path

import pandas as pd

from src.data_generation import generate_synthetic_data
from src.features import build_feature_dataset
from src.ingestion import ingest_to_bronze
from src.train import train_model
from src.transform import build_silver_tables


def test_data_generation_creates_expected_files(tmp_path):
    output_dir = tmp_path / "raw"
    generated = generate_synthetic_data(output_dir=output_dir, seed=7)

    assert set(generated.keys()) == {"customers", "transactions", "email_events", "web_sessions", "campaigns"}
    assert (output_dir / "customers.csv").exists()
    assert (output_dir / "transactions.csv").exists()
    assert (output_dir / "email_events.csv").exists()
    assert (output_dir / "web_sessions.csv").exists()
    assert (output_dir / "campaigns.csv").exists()


def test_pipeline_builds_features_and_trains_model(tmp_path):
    raw_dir = tmp_path / "raw"
    bronze_dir = tmp_path / "bronze"
    silver_dir = tmp_path / "silver"
    features_dir = tmp_path / "features"
    model_dir = tmp_path / "model"

    generate_synthetic_data(output_dir=raw_dir, seed=11)
    ingest_to_bronze(raw_dir, bronze_dir)
    build_silver_tables(bronze_dir, silver_dir)

    features_df = build_feature_dataset(silver_dir, features_dir)
    assert {"customer_id", "target"}.issubset(features_df.columns)
    assert features_df.shape[0] > 0

    result = train_model(features_df, model_dir=model_dir, experiment_name="test-experiment")
    assert result["accuracy"] >= 0.0
    assert (model_dir / "model.joblib").exists()
    assert (model_dir / "metrics.json").exists()
