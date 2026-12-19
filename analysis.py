"""Run the full KPI analysis: data -> KPI tables, charts, insights report."""
import logging

import pandas as pd

from . import charts, config, generate_sample_data, kpis

logging.basicConfig(level=logging.INFO, format="%(asctime)s | %(message)s")
log = logging.getLogger("analysis")


def build_insights(overall, dept, score) -> str:
    worst_re = dept["readmission_rate_pct"].idxmax()
    best_sat = dept["avg_satisfaction"].idxmax()
    worst_wait = dept["avg_wait_min"].idxmax()
    top_margin = dept["margin_pct"].idxmax()
    off = score[score["status"] == "Off target"]["kpi"].tolist()
    lines = [
        "# Key Insights", "",
        f"- Overall ALOS is **{overall['alos']} days** with **{overall['occupancy_pct']}%** bed occupancy.",
        f"- **{worst_re}** has the highest 30-day readmission rate ({dept.loc[worst_re, 'readmission_rate_pct']}%).",
        f"- **{worst_wait}** has the longest average wait ({dept.loc[worst_wait, 'avg_wait_min']} min).",
        f"- **{best_sat}** has the highest patient satisfaction ({dept.loc[best_sat, 'avg_satisfaction']}/5).",
        f"- **{top_margin}** has the best operating margin ({dept.loc[top_margin, 'margin_pct']}%).",
        f"- KPIs off target: {', '.join(off) if off else 'none'}.",
        "", "## Scorecard", "", "| KPI | Value | Target | Status |", "|---|---|---|---|",
    ]
    lines += [f"| {r.kpi} | {r.value} | {r.target} | {r.status} |" for r in score.itertuples()]
    return "\n".join(lines) + "\n"


def run(data_path=config.DATA_PATH):
    if not data_path.exists():
        log.info("No data found, generating synthetic data")
        generate_sample_data.generate().to_csv(data_path, index=False)
    df = kpis.prepare(pd.read_csv(data_path))
    log.info("Loaded %d encounters", len(df))

    overall = kpis.overall_kpis(df)
    dept, monthly = kpis.department_kpis(df), kpis.monthly_kpis(df)
    score = kpis.scorecard(overall)

    config.REPORTS_DIR.mkdir(exist_ok=True)
    dept.to_csv(config.REPORTS_DIR / "department_kpis.csv")
    monthly.to_csv(config.REPORTS_DIR / "monthly_kpis.csv")
    score.to_csv(config.REPORTS_DIR / "kpi_scorecard.csv", index=False)
    (config.REPORTS_DIR / "insights.md").write_text(build_insights(overall, dept, score))
    charts.make_all(dept, monthly)
    log.info("Reports and charts saved in %s", config.REPORTS_DIR)
    return overall, dept, monthly, score


if __name__ == "__main__":
    o, d, m, s = run()
    print(s.to_string(index=False))
    print(d.to_string())
