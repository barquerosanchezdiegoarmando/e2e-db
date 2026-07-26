# Databricks notebook source
# MAGIC %md
# MAGIC # 02 - Ingesta bronze
# MAGIC
# MAGIC Este notebook convierte los archivos crudos en una vista bronze con metadatos básicos.

from pathlib import Path

from src.ingestion import ingest_to_bronze

base_dir = Path("../data")
raw_dir = base_dir / "raw"
bronze_dir = base_dir / "bronze"

ingest_to_bronze(raw_dir, bronze_dir)
print(f"Bronze generado en: {bronze_dir}")
