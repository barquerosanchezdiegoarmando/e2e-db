# Databricks notebook source
# /// script
# [tool.databricks.environment]
# environment_version = "5"
# ///
# MAGIC %md
# MAGIC # 05 - Entrenamiento y MLflow
# MAGIC
# MAGIC Este notebook entrena el modelo base y registra el experimento en MLflow.
# MAGIC

# COMMAND ----------

# MAGIC %py
# MAGIC from pathlib import Path
# MAGIC
# MAGIC import pandas as pd
# MAGIC
# MAGIC from src.features import build_feature_dataset
# MAGIC from src.train import train_model
# MAGIC from src.ingestion import ingest_to_bronze
# MAGIC from src.data_generation import generate_synthetic_data
# MAGIC from src.transform import build_silver_tables
# MAGIC
# MAGIC base_dir = Path("../data")
# MAGIC raw_dir = base_dir / "raw"
# MAGIC bronze_dir = base_dir / "bronze"
# MAGIC silver_dir = base_dir / "silver"
# MAGIC features_dir = base_dir / "features"
# MAGIC model_dir = base_dir / "model"

# COMMAND ----------

feature_df = build_feature_dataset(silver_dir, features_dir)