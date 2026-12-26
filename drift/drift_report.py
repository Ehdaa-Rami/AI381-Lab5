import os

import pandas as pd
from evidently import Report
from evidently.presets import DataDriftPreset

# Load datasets
reference = pd.read_csv("data/churn_v1.csv")
current = pd.read_csv("data/churn_v2.csv")

# Handle schema change
current = current.rename(columns={"monthly_fee": "monthly_charges"})

# Features to compare
columns = [
    "tenure_months",
    "monthly_charges",
    "contract",
    "internet_service",
    "support_calls",
    "churn"
]

# Validate columns
for column in columns:
    if column not in reference.columns:
        raise ValueError(f"Missing column in V1: {column}")
    if column not in current.columns:
        raise ValueError(f"Missing column in V2: {column}")

# Keep matching columns and same order
reference = reference[columns].copy()
current = current[columns].copy()

# Treat churn as a categorical feature
reference["churn"] = reference["churn"].astype(str)
current["churn"] = current["churn"].astype(str)

# Generate Evidently data drift report
report = Report(metrics=[
    DataDriftPreset(columns=columns)
])

snapshot = report.run(
    current_data=current,
    reference_data=reference
)

# Save HTML report
os.makedirs("reports", exist_ok=True)
snapshot.save_html("reports/drift_report.html")

print("Evidently drift report generated successfully!")
print(f"Reference dataset: {len(reference)} rows")
print(f"Current dataset: {len(current)} rows")
print("Schema change handled: monthly_fee -> monthly_charges")
print("Report: reports/drift_report.html")
