"""
Listing 17.1 - Core data-quality checks (completeness, uniqueness,
timeliness) for a supply chain master-data extract, as described in Chapter 17.
Tested with Python 3.12. Requires: pandas.
"""
from __future__ import annotations
import pandas as pd
from datetime import datetime
def data_quality_report(df: pd.DataFrame, key: str, date_col: str, max_age_days: int = 30, as_of: str | None = None) -> pd.DataFrame:
    rows = []
    total = len(df)
    for col in df.columns:
        completeness = df[col].notna().mean() * 100
        rows.append({"column": col, "dimension": "completeness",
                     "result_%": round(completeness, 1)})
    uniqueness = df[key].is_unique
    rows.append({"column": key, "dimension": "uniqueness (key)",
                 "result_%": 100.0 if uniqueness else round(df[key].nunique() / total * 100, 1)})
    ages = (pd.Timestamp(as_of or datetime.now()) - pd.to_datetime(df[date_col])).dt.days
    timeliness = (ages <= max_age_days).mean() * 100
    rows.append({"column": date_col, "dimension": f"timeliness (<= {max_age_days}d)",
                 "result_%": round(timeliness, 1)})
    return pd.DataFrame(rows)
if __name__ == "__main__":
    df = pd.DataFrame({
        "material_id": ["M100", "M101", "M102", "M103", "M100"],
        "description": ["Bolt M6", "Bracket", None, "Gasket", "Bolt M6"],
        "unit_cost": [0.12, 3.40, 1.10, None, 0.12],
        "updated_on": ["2027-07-01", "2027-06-02", "2027-05-15", "2027-07-08", "2027-07-01"],
    })
    report = data_quality_report(df, key="material_id", date_col="updated_on", max_age_days=30,
                                 as_of="2027-07-15")  # fixed date: same result on every run
    print(report.to_string(index=False))
    print("\nFlag: material_id is NOT unique -> duplicate master records need cleansing.")
