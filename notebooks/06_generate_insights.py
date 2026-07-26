# Databricks notebook source
# /// script
# [tool.databricks.environment]
# environment_version = "5"
# ///
# MAGIC %md
# MAGIC # 06 - Insights de marketing
# MAGIC
# MAGIC Este notebook convierte las predicciones y features en recomendaciones simples para negocio.

# COMMAND ----------

# MAGIC %py
# MAGIC
# MAGIC from pathlib import Path
# MAGIC
# MAGIC from src.features import build_feature_dataset
# MAGIC from src.insights import generate_marketing_insights
# MAGIC from src.ingestion import ingest_to_bronze
# MAGIC from src.data_generation import generate_synthetic_data
# MAGIC from src.transform import build_silver_tables
# MAGIC
# MAGIC base_dir = Path("../data")
# MAGIC raw_dir = base_dir / "raw"
# MAGIC bronze_dir = base_dir / "bronze"
# MAGIC silver_dir = base_dir / "silver"
# MAGIC features_dir = base_dir / "features"
# MAGIC insights_dir = base_dir / "insights"
# MAGIC

# COMMAND ----------

# MAGIC %py
# MAGIC feature_df = build_feature_dataset(silver_dir, features_dir)
# MAGIC
# MAGIC insights = generate_marketing_insights(feature_df, output_dir=insights_dir)
# MAGIC print(insights.head().to_string(index=False))
# MAGIC print(insights.head().to_string(index=False))