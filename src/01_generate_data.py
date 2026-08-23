"""
01_generate_data.py
--------------------
Synthetic HR dataset. PORTFOLIO / DEMO project - no real employee data.
Correlations are hand-tuned to mirror well-documented real attrition
drivers (low satisfaction, overtime, stalled promotions).
"""
import numpy as np
import pandas as pd
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"
RAW.mkdir(parents=True, exist_ok=True)

rng = np.random.default_rng(7)
N = 10000

department = rng.choice(
    ["Sales", "Engineering", "Customer Support", "Operations", "Finance", "HR"],
    size=N, p=[0.22, 0.28, 0.20, 0.15, 0.09, 0.06]
)
tenure_years = np.clip(rng.exponential(3.2, N), 0.1, 20).round(1)
monthly_salary = np.clip(rng.normal(55000, 18000, N), 18000, 200000).round(0)
satisfaction_score = rng.integers(1, 6, N)
overtime_flag = rng.random(N) < 0.28
num_promotions_5y = rng.poisson(0.55, N)
distance_from_home_km = np.clip(rng.exponential(12, N), 0.5, 90).round(1)

# Customer Support gets systematically more overtime and lower satisfaction
overtime_flag = overtime_flag | ((department == "Customer Support") & (rng.random(N) < 0.30))
satisfaction_score = np.where(
    (department == "Customer Support") & (rng.random(N) < 0.4),
    np.clip(satisfaction_score - 1, 1, 5),
    satisfaction_score,
)

stalled = (tenure_years >= 3) & (num_promotions_5y == 0)

logit = (
    -2.6
    + 1.3 * (satisfaction_score <= 2)
    + 1.1 * overtime_flag
    + 1.4 * stalled
    + 0.02 * distance_from_home_km
    - 0.05 * tenure_years
)
p_attr = 1 / (1 + np.exp(-logit))
attrited = rng.random(N) < p_attr

df = pd.DataFrame({
    "employee_id": [f"EMP{20000+i}" for i in range(N)],
    "department": department,
    "tenure_years": tenure_years,
    "monthly_salary": monthly_salary.astype(int),
    "satisfaction_score": satisfaction_score,
    "overtime_flag": overtime_flag,
    "num_promotions_5y": num_promotions_5y,
    "distance_from_home_km": distance_from_home_km,
    "attrited": attrited,
})

df.to_csv(RAW / "employees.csv", index=False)
print(f"generated {len(df):,} employees -> {RAW/'employees.csv'}")
print(df["attrited"].value_counts(normalize=True).round(3))
