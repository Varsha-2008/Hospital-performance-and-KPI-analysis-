"""Generate SYNTHETIC hospital encounter data (no real patient data)."""
import argparse

import numpy as np
import pandas as pd

from . import config

# los_mean, cost_per_day, mortality, wait_mean_min, satisfaction_mean, followup_prob
DEPT = {
    "Emergency":        (2.5, 1800, 0.020, 70, 3.5, 0.10),
    "Cardiology":       (6.0, 2600, 0.035, 35, 4.0, 0.20),
    "Orthopedics":      (4.5, 2200, 0.004, 25, 4.3, 0.06),
    "Pediatrics":       (3.5, 1500, 0.002, 30, 4.4, 0.07),
    "Oncology":         (7.5, 3200, 0.040, 28, 4.1, 0.16),
    "General Medicine": (5.0, 1400, 0.015, 40, 3.8, 0.14),
}
WEIGHTS = {"Emergency": 0.22, "Cardiology": 0.16, "Orthopedics": 0.14,
           "Pediatrics": 0.14, "Oncology": 0.08, "General Medicine": 0.26}


def _encounter(rng, eid, pid, dept, admit):
    los_m, cpd, mort, wait_m, sat_m, _ = DEPT[dept]
    emergency = dept == "Emergency" or rng.random() < 0.4
    los = max(1, int(round(rng.gamma(2.5, los_m / 2.5))))
    cost = max(500.0, los * cpd * rng.normal(1, 0.15))
    died = rng.random() < mort
    sat = np.nan if (died or rng.random() < 0.05) else float(np.clip(round(rng.normal(sat_m, 0.8)), 1, 5))
    return {
        "encounter_id": f"E{eid:06d}", "patient_id": f"P{pid:05d}", "department": dept,
        "admission_type": "Emergency" if emergency else "Elective",
        "admit_date": admit.normalize(), "discharge_date": admit.normalize() + pd.Timedelta(days=los),
        "wait_time_min": round(float(rng.gamma(2.0, (wait_m if emergency else 15) / 2.0)), 1),
        "died": int(died), "satisfaction": sat,
        "total_cost": round(cost, 2), "billed_amount": round(cost * rng.normal(1.10, 0.12), 2),
    }


def generate(n_base: int = 4500, seed: int = 7) -> pd.DataFrame:
    rng = np.random.default_rng(seed)
    start, end = pd.Timestamp("2024-01-01"), pd.Timestamp("2024-12-31")
    depts, probs = list(WEIGHTS), list(WEIGHTS.values())
    rows, eid = [], 1
    for _ in range(n_base):
        dept = rng.choice(depts, p=probs)
        pid = int(rng.integers(1, 9000))
        admit = start + pd.Timedelta(days=int(rng.integers(0, 366)))
        rec = _encounter(rng, eid, pid, dept, admit); eid += 1
        rows.append(rec)
        if not rec["died"] and rng.random() < DEPT[dept][5]:   # planned follow-up -> readmission
            gap = int(rng.integers(2, 30))
            rows.append(_encounter(rng, eid, pid, dept, rec["discharge_date"] + pd.Timedelta(days=gap))); eid += 1
    df = pd.DataFrame(rows)
    df = df[df["discharge_date"] <= end].sort_values("admit_date").reset_index(drop=True)
    df["encounter_id"] = [f"E{i:06d}" for i in range(1, len(df) + 1)]
    return df


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default=str(config.DATA_PATH))
    a = ap.parse_args()
    out = generate()
    out.to_csv(a.out, index=False)
    print(f"Wrote {len(out)} synthetic encounters to {a.out}")
