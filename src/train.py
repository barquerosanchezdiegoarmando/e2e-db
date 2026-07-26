from __future__ import annotations

import json
import os
from pathlib import Path

import joblib
import mlflow
import mlflow.sklearn
import numpy as np
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
from sklearn.model_selection import train_test_split


def train_model(feature_df: pd.DataFrame, model_dir: str | Path | None = None, experiment_name: str = "marketing-engagement") -> dict[str, float]:
    """Train a baseline logistic regression model and log it with MLflow."""
    if model_dir is None:
        model_dir = Path("models")
    model_dir = Path(model_dir).resolve()
    model_dir.mkdir(parents=True, exist_ok=True)

    feature_columns = [col for col in feature_df.columns if col not in {"customer_id", "target"}]
    X = feature_df[feature_columns]
    y = feature_df["target"]

    if y.nunique() < 2:
        raise ValueError("The target must contain at least two classes for training.")

    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, random_state=42, stratify=y)

    model = LogisticRegression(max_iter=1000)
    model.fit(X_train, y_train)

    predictions = model.predict(X_test)
    accuracy = accuracy_score(y_test, predictions)

    repo_root = Path(__file__).resolve().parents[1]
    os.environ["MLFLOW_ALLOW_FILE_STORE"] = "true"
    mlflow.set_tracking_uri(f"file:///{repo_root / 'mlruns'}")
    mlflow.set_experiment(experiment_name)
    with mlflow.start_run(run_name="baseline-logistic") as run:
        mlflow.log_params({"model": "logistic_regression", "test_size": 0.25, "random_state": 42})
        mlflow.log_metric("accuracy", float(accuracy))
        mlflow.log_metric("train_size", len(X_train))
        mlflow.log_metric("test_size", len(X_test))
        mlflow.sklearn.log_model(model, artifact_path="model")
        mlflow.log_text(classification_report(y_test, predictions), "classification_report.txt")
        mlflow.log_dict({"confusion_matrix": confusion_matrix(y_test, predictions).tolist()}, "confusion_matrix.json")

    joblib.dump(model, model_dir / "model.joblib")
    with open(model_dir / "metrics.json", "w", encoding="utf-8") as handle:
        json.dump({"accuracy": float(accuracy)}, handle, indent=2)

    with open(model_dir / "feature_columns.json", "w", encoding="utf-8") as handle:
        json.dump(feature_columns, handle, indent=2)

    return {"accuracy": float(accuracy)}
