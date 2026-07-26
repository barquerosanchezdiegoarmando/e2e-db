# Databricks notebook source
# /// script
# [tool.databricks.environment]
# environment_version = "5"
# ///
# MAGIC %md
# MAGIC # 02 - Ingesta bronze
# MAGIC
# MAGIC Este notebook convierte los archivos crudos en una vista bronze con metadatos básicos.

# COMMAND ----------

# MAGIC %py
# MAGIC
# MAGIC from pathlib import Path
# MAGIC
# MAGIC from src.ingestion import ingest_to_bronze
# MAGIC

# COMMAND ----------

# MAGIC %py
# MAGIC
# MAGIC base_dir = Path("../data")
# MAGIC raw_dir = base_dir / "raw"
# MAGIC bronze_dir = base_dir / "bronze"
# MAGIC

# COMMAND ----------


ingest_to_bronze(raw_dir, bronze_dir)
print(f"Bronze generado en: {bronze_dir}")