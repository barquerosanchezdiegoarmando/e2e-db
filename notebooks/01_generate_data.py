# Databricks notebook source
# MAGIC %md
# MAGIC # 01 - Generación de datos sintéticos
# MAGIC
# MAGIC Este notebook genera los datos crudos del proyecto y los deja listos para la etapa de ingesta.

from pathlib import Path

from src.data_generation import generate_synthetic_data

base_dir = Path("../data")
raw_dir = base_dir / "raw"

generate_synthetic_data(output_dir=raw_dir, seed=11)
print(f"Datos generados en: {raw_dir}")
