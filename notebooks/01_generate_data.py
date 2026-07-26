# Databricks notebook source
# /// script
# [tool.databricks.environment]
# environment_version = "5"
# ///
# MAGIC %md
# MAGIC # 01 - Generación de datos sintéticos
# MAGIC
# MAGIC Este notebook genera los datos crudos del proyecto y los deja listos para la etapa de ingesta.
# MAGIC

# COMMAND ----------

from pathlib import Path

# COMMAND ----------

from src.data_generation import generate_synthetic_data

# COMMAND ----------

base_dir = Path("../data")
raw_dir = base_dir / "raw"

# COMMAND ----------

print(base_dir)
print(raw_dir)

# COMMAND ----------


generate_synthetic_data(output_dir=raw_dir, seed=77)
print(f"Datos generados en: {raw_dir}")