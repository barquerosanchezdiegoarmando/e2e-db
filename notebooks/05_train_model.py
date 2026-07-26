# Databricks notebook source
# MAGIC %md
# MAGIC # 05 - Entrenamiento y MLflow
# MAGIC
# MAGIC Este notebook entrena el modelo base y registra el experimento en MLflow.

from pathlib import Path

import pandas as pd

from src.features import build_feature_dataset
from src.train import train_model
from src.ingestion import ingest_to_bronze
from src.data_generation import generate_synthetic_data
from src.transform import build_silver_tables

base_dir = Path("../data")
raw_dir = base_dir / "raw"
bronze_dir = base_dir / "bronze"
silver_dir = base_dir / "silver"
features_dir = base_dir / "features"
model_dir = base_dir / "model"

generate_synthetic_data(output_dir=raw_dir, seed=11)
ingest_to_bronze(raw_dir, bronze_dir)
build_silver_tables(bronze_dir, silver_dir)
feature_df = build_feature_dataset(silver_dir, features_dir)
metrics = train_model(feature_df, model_dir=model_dir, experiment_name="marketing-engagement")
print(metrics)
