from __future__ import annotations

from pathlib import Path

import pandas as pd


def ingest_to_bronze(raw_dir: str | Path, bronze_dir: str | Path) -> dict[str, pd.DataFrame]:
    """Read raw CSVs and persist them in a bronze-like folder with basic metadata."""
    raw_dir = Path(raw_dir)
    bronze_dir = Path(bronze_dir)
    bronze_dir.mkdir(parents=True, exist_ok=True)

    datasets = {}
    for csv_path in sorted(raw_dir.glob("*.csv")):
        df = pd.read_csv(csv_path)
        df = df.copy()
        df["source_file"] = csv_path.name
        df["ingest_timestamp"] = pd.Timestamp.utcnow().strftime("%Y-%m-%d %H:%M:%S")
        output_path = bronze_dir / csv_path.name
        df.to_csv(output_path, index=False)
        datasets[csv_path.stem] = df

    return datasets
