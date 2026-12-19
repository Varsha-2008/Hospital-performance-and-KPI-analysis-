# 🏥 Healthcare Data Cleaning & Preparation

![Python](https://img.shields.io/badge/Python-3.9%2B-blue?logo=python&logoColor=white)
![pandas](https://img.shields.io/badge/pandas-2.x-150458?logo=pandas&logoColor=white)
![Tests](https://img.shields.io/badge/tests-pytest-brightgreen)
![License](https://img.shields.io/badge/license-MIT-lightgrey)
![Data](https://img.shields.io/badge/data-synthetic-orange)

A reproducible Python pipeline that turns messy patient records into a clean, anonymized, analysis-ready dataset, with automated quality checks and unit tests.

> ⚠️ This project uses **100% synthetic data**. Never commit real patient data (PHI) to GitHub.

## 📑 Table of Contents
- [Problem Statement](#-problem-statement)
- [Features](#-features)
- [Before vs After](#-before-vs-after)
- [Project Structure](#-project-structure)
- [Quick Start](#-quick-start)
- [Pipeline Steps](#-pipeline-steps)
- [Data Quality Report](#-data-quality-report)
- [Privacy Notes](#-privacy-notes)
- [Roadmap](#-roadmap)
- [Contributing](#-contributing)
- [License](#-license)

## 🎯 Problem Statement
Real-world healthcare data is messy: inconsistent labels, mixed date formats, impossible values, duplicates, missing entries and personal identifiers. Analysis or ML on such data gives unreliable results. This project builds a documented, testable pipeline that fixes these problems step by step.

## ✨ Features
- Column name standardization and text cleanup
- Duplicate removal
- Gender label standardization
- Mixed date format parsing and date-logic fixes (discharge before admission)
- Blood pressure split into systolic / diastolic
- Temperature unit fix (°F → °C)
- Outlier handling using clinical valid ranges
- Missing value imputation with `*_was_missing` flags
- Feature engineering: BMI, length of stay, age group
- Anonymization (name dropped, ID hashed)
- Automated before/after quality report and validation checks
- Unit tests with pytest

## 🔄 Before vs After
| Field | Raw (messy) | Cleaned |
|---|---|---|
| Gender | `FEMALE`, `f`, `Female`, `unknown` | `Female`, `Unknown` |
| Admission date | `Mar 05, 2023`, `03/05/2023`, `2023-03-05` | `2023-03-05` |
| Blood pressure | `120/80`, `N/A` | `bp_systolic=120`, `bp_diastolic=80` |
| Temperature | `98.6` (°F) | `37.0` (°C) |
| Age | `200`, `-4`, blank | out-of-range removed, median imputed |
| Patient ID / Name | `P1001`, `Arun Kumar` | hashed ID, name removed |

| Metric | Before | After |
|---|---|---|
| Rows | 515 | 500 |
| Duplicate rows | 15 | 0 |
| Columns with missing values | age (26), gender (25), blood_pressure (6), heart_rate (25), temperature (27), weight_kg (26), glucose (27), diagnosis (26), insurance_type (26) | discharge_date (6), length_of_stay_days (6) |

## 📁 Project Structure
```
healthcare-data-cleaning/
├── data/
│   ├── raw/                      # messy input
│   └── processed/                # cleaned output
├── docs/
│   ├── data_dictionary.md
│   └── cleaning_decisions.md
├── reports/                      # data_quality_report.json
├── src/
│   ├── config.py                 # ranges, mappings, paths
│   ├── cleaning.py               # cleaning functions
│   ├── validation.py             # profiling + checks
│   ├── generate_sample_data.py   # synthetic messy data
│   └── pipeline.py               # end-to-end runner
├── tests/
├── requirements.txt
├── Makefile
└── README.md
```

## 🚀 Quick Start
```bash
git clone https://github.com/<your-username>/healthcare-data-cleaning.git
cd healthcare-data-cleaning
python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt

python -m src.generate_sample_data   # creates data/raw/sample_patients_raw.csv
python -m src.pipeline               # creates data/processed/patients_clean.csv
pytest -q                            # run tests
```

Use your own file:
```bash
python -m src.pipeline --input path/to/file.csv --output data/processed/out.csv
```

## 🧹 Pipeline Steps
| # | Step | What it does |
|---|---|---|
| 1 | Clean text | Trim spaces, placeholders (`N/A`, `?`) → NaN |
| 2 | Remove duplicates | Exact rows and same patient + admission date |
| 3 | Standardize gender | Map variants to standard labels |
| 4 | Parse dates | Handles multiple formats |
| 5 | Coerce numeric | Text → numbers |
| 6 | Split BP | `120/80` → two columns |
| 7 | Fix temperature | °F → °C |
| 8 | Apply ranges | Impossible values → NaN |
| 9 | Fix date logic | Invalid discharge → blank |
| 10 | Impute | Median / "Unknown" |
| 11 | Add features | BMI, length of stay, age group |
| 12 | Anonymize | Drop name, hash ID |

Design reasons for each decision are in [docs/cleaning_decisions.md](docs/cleaning_decisions.md) and the columns are explained in [docs/data_dictionary.md](docs/data_dictionary.md).

## ✅ Data Quality Report
Generated automatically at `reports/data_quality_report.json`. Validation checks on the cleaned data:

| Check | Result |
|---|---|
| `no_duplicate_rows` | ✅ Pass |
| `no_missing_values_in_core_columns` | ✅ Pass |
| `gender_standardized` | ✅ Pass |
| `discharge_not_before_admission` | ✅ Pass |
| `no_direct_identifiers` | ✅ Pass |
| `age_in_range` | ✅ Pass |
| `heart_rate_in_range` | ✅ Pass |
| `temperature_in_range` | ✅ Pass |
| `weight_kg_in_range` | ✅ Pass |
| `height_cm_in_range` | ✅ Pass |
| `glucose_in_range` | ✅ Pass |
| `bp_systolic_in_range` | ✅ Pass |
| `bp_diastolic_in_range` | ✅ Pass |

## 🔒 Privacy Notes
- Change `SALT` in `src/config.py` before real use.
- Real datasets are git-ignored via `.gitignore`.
- Follow HIPAA / local data-protection rules when handling real patient data.

## 🛠 Tech Stack
Python · pandas · NumPy · pytest

## 🗺 Roadmap
- [ ] Jupyter notebook for EDA
- [ ] Streamlit data-quality dashboard
- [ ] Great Expectations validation
- [ ] Dockerfile and GitHub Actions CI

## 🤝 Contributing
Issues and pull requests are welcome. Please run `pytest -q` before submitting.

## 📄 License
MIT. See [LICENSE](LICENSE).

## 👤 Author
**<your-name>** · [GitHub](https://github.com/<your-username>) · [LinkedIn](https://linkedin.com/in/<your-profile>)
