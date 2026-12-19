"""Chart generation (matplotlib, saved as PNG)."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

from . import config


def _save(fig, name):
    config.CHARTS_DIR.mkdir(parents=True, exist_ok=True)
    fig.tight_layout()
    fig.savefig(config.CHARTS_DIR / name, dpi=130)
    plt.close(fig)


def make_all(dept, monthly):
    # 1 Monthly ALOS and occupancy
    fig, ax = plt.subplots(figsize=(8, 4))
    ax.plot(monthly.index, monthly["alos"], marker="o", color="#1f77b4", label="ALOS (days)")
    ax.set_ylabel("ALOS (days)"); ax.tick_params(axis="x", rotation=45)
    ax2 = ax.twinx()
    ax2.plot(monthly.index, monthly["occupancy_pct"], marker="s", color="#ff7f0e", label="Occupancy %")
    ax2.set_ylabel("Occupancy (%)")
    ax.set_title("Monthly ALOS and Bed Occupancy")
    _save(fig, "01_monthly_alos_occupancy.png")

    # 2 Readmission by department
    d = dept.sort_values("readmission_rate_pct")
    fig, ax = plt.subplots(figsize=(8, 4))
    ax.barh(d.index, d["readmission_rate_pct"], color="#d62728")
    ax.axvline(config.TARGETS["readmission_rate_pct"][0], ls="--", color="black", label="Target")
    ax.set_xlabel("30-day readmission rate (%)"); ax.set_title("Readmission Rate by Department"); ax.legend()
    _save(fig, "02_readmission_by_department.png")

    # 3 Satisfaction vs wait time
    fig, ax = plt.subplots(figsize=(7, 4.5))
    ax.scatter(dept["avg_wait_min"], dept["avg_satisfaction"], s=120, color="#2ca02c")
    for name, r in dept.iterrows():
        ax.annotate(name, (r["avg_wait_min"], r["avg_satisfaction"]), textcoords="offset points", xytext=(6, 6), fontsize=8)
    ax.set_xlabel("Average wait time (min)"); ax.set_ylabel("Average satisfaction (1-5)")
    ax.set_title("Satisfaction vs Wait Time")
    _save(fig, "03_satisfaction_vs_wait.png")

    # 4 Margin and mortality by department
    fig, axes = plt.subplots(1, 2, figsize=(10, 4))
    dept["margin_pct"].sort_values().plot.barh(ax=axes[0], color="#9467bd"); axes[0].set_title("Operating Margin (%)")
    dept["mortality_rate_pct"].sort_values().plot.barh(ax=axes[1], color="#8c564b"); axes[1].set_title("Mortality Rate (%)")
    for a in axes: a.set_ylabel("")
    _save(fig, "04_margin_mortality.png")
