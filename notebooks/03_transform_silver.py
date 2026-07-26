# Databricks notebook source
# /// script
# [tool.databricks.environment]
# environment_version = "5"
# ///
# MAGIC %md
# MAGIC # 03 - Transformación silver
# MAGIC
# MAGIC Este notebook limpia y estandariza los datos para preparar la capa silver.
# MAGIC

# COMMAND ----------


from pathlib import Path

from src.transform import build_silver_tables

base_dir = Path("../data")
bronze_dir = base_dir / "bronze"
silver_dir = base_dir / "silver"

build_silver_tables(bronze_dir, silver_dir)
print(f"Silver generado en: {silver_dir}")