"""KPI calculations. All functions are pure and take/return DataFrames."""
import numpy as np
import pandas as pd

from . import config


def flag_readmissions(df: pd.DataFrame, window: int = 30) -> pd.DataFrame:
    """Mark an encounter as a readmission if the same patient was discharged
    from a previous stay within `window` days before this admission."""
    df = df.sort_values(["patient_id", "admit_date"]).copy()
    prev_discharge = df.groupby("patient_id")["discharge_date"].shift(1)
    gap = (df["admit_date"] - prev_discharge).dt.days
    df["is_readmission_30d"] = gap.between(0, window)
    return df.sort_index()


def prepare(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    for c in ["admit_date", "discharge_date"]:
        df[c] = pd.to_datetime(df[c])
    df["los_days"] = (df["discharge_date"] - df["admit_date"]).dt.days
    df = df[df["los_days"] >= 0].drop_duplicates("encounter_id").reset_index(drop=True)
    df["month"] = df["discharge_date"].dt.to_period("M").astype(str)
    return flag_readmissions(df)


def summarize(g: pd.DataFrame, beds: int, days: int) -> dict:
    """Compute all KPIs for a group of encounters."""
    billed, cost = g["billed_amount"].sum(), g["total_cost"].sum()
    return {
        "encounters": len(g),
        "alos": round(g["los_days"].mean(), 2),
        "occupancy_pct": round(g["los_days"].sum() / (beds * days) * 100, 1),
        "readmission_rate_pct": round(g["is_readmission_30d"].mean() * 100, 1),
        "mortality_rate_pct": round(g["died"].mean() * 100, 2),
        "avg_wait_min": round(g["wait_time_min"].mean(), 1),
        "avg_satisfaction": round(g["satisfaction"].mean(), 2),
        "avg_cost": round(g["total_cost"].mean(), 0),
        "margin_pct": round((billed - cost) / billed * 100, 1) if billed else np.nan,
    }


def _period_days(df: pd.DataFrame) -> int:
    return (df["discharge_date"].max() - df["admit_date"].min()).days + 1


def overall_kpis(df: pd.DataFrame) -> dict:
    return summarize(df, sum(config.BEDS.values()), _period_days(df))


def department_kpis(df: pd.DataFrame) -> pd.DataFrame:
    days = _period_days(df)
    rows = [{"department": d, **summarize(g, config.BEDS[d], days)} for d, g in df.groupby("department")]
    return pd.DataFrame(rows).set_index("department")


def monthly_kpis(df: pd.DataFrame) -> pd.DataFrame:
    beds = sum(config.BEDS.values())
    rows = [{"month": m, **summarize(g, beds, pd.Period(m).days_in_month)} for m, g in df.groupby("month")]
    return pd.DataFrame(rows).set_index("month")


def scorecard(overall: dict) -> pd.DataFrame:
    rows = []
    for k, (target, better) in config.TARGETS.items():
        v = overall[k]
        ok = v <= target if better == "lower" else v >= target
        rows.append({"kpi": config.KPI_LABELS[k], "value": v, "target": target,
                     "status": "On target" if ok else "Off target"})
    return pd.DataFrame(rows)
