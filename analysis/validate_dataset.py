"""Recompute descriptive summaries of the prepared workbook CSV.

This is a portfolio audit, not the original coursework notebook.
Run from any working directory; output paths are relative to the repository.
"""
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "earthquake_dataset_prepared_for_tableau.csv"
RESULTS = ROOT / "results"


def main():
    df = pd.read_csv(DATA)
    RESULTS.mkdir(exist_ok=True)
    flags = df["location_country_potential_mismatch"].astype(str).str.lower()
    if not flags.isin(["true", "false"]).all():
        raise ValueError("Unrecognized location mismatch flag")

    summary = {
        "records": len(df),
        "columns": len(df.columns),
        "first_year": int(df["year"].min()),
        "last_year": int(df["year"].max()),
        "distinct_country_labels": df["country"].nunique(),
        "distinct_continent_labels": df["continent"].nunique(),
        "missing_cells": int(df.isna().sum().sum()),
        "full_row_duplicates": int(df.duplicated().sum()),
        "magnitude_min": df["magnitude"].min(),
        "magnitude_max": df["magnitude"].max(),
        "magnitude_mean": round(df["magnitude"].mean(), 2),
        "depth_min_km": df["depth"].min(),
        "depth_max_km": df["depth"].max(),
        "depth_mean_km": round(df["depth"].mean(), 2),
        "potential_location_country_mismatches": int(flags.eq("true").sum()),
    }
    pd.DataFrame(summary.items(), columns=["metric", "value"]).to_csv(
        RESULTS / "dataset_summary.csv", index=False
    )

    categories = []
    for field in ("magnitude_category", "depth_category", "tsunami_status", "risk_category"):
        for label, count in df[field].value_counts().items():
            categories.append((field, label, count, round(count / len(df) * 100, 2)))
    pd.DataFrame(
        categories, columns=["field", "label", "records", "percent"]
    ).to_csv(RESULTS / "category_distributions.csv", index=False)

    annual = df.groupby("year").size().rename("records").sort_index().to_frame()
    annual["year_over_year_change_percent"] = annual["records"].pct_change().mul(100).round(2)
    annual.to_csv(RESULTS / "annual_counts.csv")
    print(f"Verified {len(df)} records; summaries written to {RESULTS}")


if __name__ == "__main__":
    main()
