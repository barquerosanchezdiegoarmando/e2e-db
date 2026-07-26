from __future__ import annotations

from pathlib import Path
from typing import Dict

import numpy as np
import pandas as pd


def generate_synthetic_data(output_dir: str | Path | None = None, seed: int = 42) -> Dict[str, pd.DataFrame]:
    """Generate a small synthetic marketing dataset and save CSV files."""
    if output_dir is None:
        output_dir = Path("data/raw")
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    rng = np.random.default_rng(seed)

    n_customers = 250
    customer_ids = np.arange(1, n_customers + 1)
    customers = pd.DataFrame(
        {
            "customer_id": customer_ids,
            "age": rng.integers(18, 72, size=n_customers),
            "segment": rng.choice(["new", "regular", "vip"], size=n_customers, p=[0.3, 0.5, 0.2]),
            "region": rng.choice(["north", "south", "east", "west"], size=n_customers, p=[0.25, 0.25, 0.25, 0.25]),
            "signup_channel": rng.choice(["email", "social", "search", "direct"], size=n_customers, p=[0.2, 0.3, 0.2, 0.3]),
        }
    )

    transactions = pd.DataFrame(
        {
            "transaction_id": np.arange(1, n_customers * 3 + 1),
            "customer_id": np.repeat(customer_ids, 3),
            "amount": np.round(rng.uniform(10, 300, size=n_customers * 3), 2),
            "channel": rng.choice(["web", "app", "store"], size=n_customers * 3, p=[0.5, 0.3, 0.2]),
            "transaction_date": pd.date_range("2024-01-01", periods=n_customers * 3, freq="D"),
        }
    )

    email_events = pd.DataFrame(
        {
            "email_id": np.arange(1, n_customers * 2 + 1),
            "customer_id": np.repeat(customer_ids, 2),
            "opened": rng.integers(0, 2, size=n_customers * 2),
            "clicked": rng.integers(0, 2, size=n_customers * 2),
            "sent_date": pd.date_range("2024-01-01", periods=n_customers * 2, freq="D"),
        }
    )

    web_sessions = pd.DataFrame(
        {
            "session_id": np.arange(1, n_customers * 4 + 1),
            "customer_id": np.repeat(customer_ids, 4),
            "session_duration": rng.integers(30, 600, size=n_customers * 4),
            "page_views": rng.integers(1, 8, size=n_customers * 4),
            "session_date": pd.date_range("2024-01-01", periods=n_customers * 4, freq="D"),
        }
    )

    campaigns = pd.DataFrame(
        {
            "campaign_id": np.arange(1, 21),
            "campaign_name": [f"campaign_{i}" for i in range(1, 21)],
            "channel": rng.choice(["email", "social", "search"], size=20, p=[0.4, 0.3, 0.3]),
            "start_date": pd.date_range("2024-01-01", periods=20, freq="W"),
            "budget": np.round(rng.uniform(1000, 10000, size=20), 2),
        }
    )

    datasets = {
        "customers": customers,
        "transactions": transactions,
        "email_events": email_events,
        "web_sessions": web_sessions,
        "campaigns": campaigns,
    }

    for name, df in datasets.items():
        df.to_csv(output_dir / f"{name}.csv", index=False)

    return datasets
