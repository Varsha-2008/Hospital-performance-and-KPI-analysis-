"""Configuration: paths, bed capacity, KPI targets."""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA_PATH = ROOT / "data" / "hospital_encounters.csv"
REPORTS_DIR = ROOT / "reports"
CHARTS_DIR = REPORTS_DIR / "charts"

# Staffed beds per department (used for occupancy rate)
BEDS = {
    "Emergency": 10,
    "Cardiology": 18,
    "Orthopedics": 14,
    "Pediatrics": 14,
    "Oncology": 12,
    "General Medicine": 24,
}

# KPI targets: (target value, "lower" or "higher" is better)
TARGETS = {
    "alos": (5.0, "lower"),
    "readmission_rate_pct": (12.0, "lower"),
    "mortality_rate_pct": (2.5, "lower"),
    "avg_wait_min": (45.0, "lower"),
    "avg_satisfaction": (4.0, "higher"),
    "margin_pct": (10.0, "higher"),
}

KPI_LABELS = {
    "alos": "Average length of stay (days)",
    "readmission_rate_pct": "30-day readmission rate (%)",
    "mortality_rate_pct": "Mortality rate (%)",
    "avg_wait_min": "Average wait time (min)",
    "avg_satisfaction": "Patient satisfaction (1-5)",
    "margin_pct": "Operating margin (%)",
}
