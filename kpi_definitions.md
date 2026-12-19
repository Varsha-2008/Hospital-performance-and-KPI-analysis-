# KPI Definitions

| KPI | Formula | Target |
|---|---|---|
| ALOS (Average Length of Stay) | mean(discharge date - admit date) in days | ≤ 5.0 |
| Bed Occupancy % | total bed-days used / (beds × days in period) × 100 | 70-85% is healthy |
| 30-day Readmission Rate | readmissions within 30 days of a prior discharge / total encounters × 100 | ≤ 12% |
| Mortality Rate | deaths / total encounters × 100 | ≤ 2.5% |
| Average Wait Time | mean(wait_time_min) | ≤ 45 min |
| Patient Satisfaction | mean score (1-5), missing excluded | ≥ 4.0 |
| Operating Margin % | (billed - cost) / billed × 100 | ≥ 10% |

## Assumptions
- Monthly KPIs are attributed to the **discharge month**. Monthly occupancy is therefore approximate.
- A readmission is counted on the *returning* encounter, using the same patient's previous discharge.
- Targets are illustrative and live in `src/config.py`. Replace them with your hospital's benchmarks.
- Data is fully synthetic.
