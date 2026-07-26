# Databricks notebook source
# MAGIC %md
# MAGIC # 06 - Insights de marketing
# MAGIC
# MAGIC Este notebook convierte las predicciones y features en recomendaciones simples para negocio.

from pathlib import Path

from src.features import build_feature_dataset
from src.insights import generate_marketing_insights
from src.ingestion import ingest_to_bronze
from src.data_generation import generate_synthetic_data
from src.transform import build_silver_tables

base_dir = Path("../data")
raw_dir = base_dir / "raw"
bronze_dir = base_dir / "bronze"
silver_dir = base_dir / "silver"
features_dir = base_dir / "features"
insights_dir = base_dir / "insights"

generate_synthetic_data(output_dir=raw_dir, seed=11)
ingest_to_bronze(raw_dir, bronze_dir)
build_silver_tables(bronze_dir, silver_dir)
feature_df = build_feature_dataset(silver_dir, features_dir)
insights = generate_marketing_insights(feature_df, output_dir=insights_dir)
print(insights.head().to_string(index=False))
