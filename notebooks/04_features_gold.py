# Databricks notebook source
# /// script
# [tool.databricks.environment]
# environment_version = "5"
# ///
# MAGIC %md
# MAGIC # 04 - Features gold
# MAGIC
# MAGIC Este notebook construye el dataset gold y el target de negocio.

# COMMAND ----------

from pathlib import Path

from src.features import build_feature_dataset

base_dir = Path("../data")
silver_dir = base_dir / "silver"
features_dir = base_dir / "features"

build_feature_dataset(silver_dir, features_dir)
print(f"Features generadas en: {features_dir}")