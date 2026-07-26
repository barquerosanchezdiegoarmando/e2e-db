from __future__ import annotations

from pathlib import Path

import pandas as pd


def build_silver_tables(bronze_dir: str | Path, silver_dir: str | Path) -> dict[str, pd.DataFrame]:
    """Clean bronze data into silver datasets."""
    bronze_dir = Path(bronze_dir)
    silver_dir = Path(silver_dir)
    silver_dir.mkdir(parents=True, exist_ok=True)

    tables = {}
    for csv_path in sorted(bronze_dir.glob("*.csv")):
        df = pd.read_csv(csv_path)
        df = df.drop_duplicates().copy()
        for column in df.columns:
            if df[column].dtype == "object":
                df[column] = df[column].astype(str).str.strip()
        df = df.fillna({col: "unknown" for col in df.columns if df[col].dtype == "object"})
        output_path = silver_dir / csv_path.name
        df.to_csv(output_path, index=False)
        tables[csv_path.stem] = df

    return tables
