# Credit Card Transaction & Fraud Pattern Analysis

An exploratory HCL training project that analyzes the public credit-card fraud dataset using Python and Oracle SQL, with visual analysis intended for Power BI.

## Project overview

The dataset contains 284,807 transactions and 31 columns. The target column is `Class`:
- `0`: legitimate transaction
- `1`: fraudulent transaction

The dataset is highly imbalanced: 492 fraud cases and 284,315 legitimate cases.

## Objectives

- Explore transaction data and check data quality.
- Compare legitimate and fraudulent transaction patterns.
- Implement three transparent, rule-based fraud indicators.
- Combine the rules and evaluate precision and recall.
- Prepare Oracle SQL analyses for transaction velocity, duplicate records, and a midnight-window check.
- Generate charts for exploratory analysis.

## Technology

- Python 3
- pandas, NumPy, Matplotlib, Seaborn
- scikit-learn (metrics)
- Oracle SQL / SQL Developer
- Power BI Desktop (dashboard work is described in the project report; the PBIX file is not included in this repository)

## Repository structure

```text
HCL-PROJECT/
├── oracle_sql/
│   ├── 01_create_table.sql
│   ├── 02_velocity_checks.sql
│   ├── 03_duplicate_detection.sql
│   └── 04_midnight_testing.sql
├── python/
│   ├── 01_data_exploration.py
│   ├── 02_data_visualization.py
│   └── 03_fraud_detection.py
├── results/
│   └── charts/
├── PROJECT_REPORT.md
├── Project_Report.docx.txt
├── requirements.txt
└── README.md
```

## Dataset setup

The raw CSV is intentionally excluded from Git. Obtain the Credit Card Fraud Detection dataset and place the file at:

```text
dataset/raw/creditcard.csv
```

The expected filename is `creditcard.csv`. Do not commit the raw or processed dataset unless you have checked the dataset's redistribution terms.

## Run the Python analysis

Run these commands from the repository root.

### 1. Create and activate a virtual environment (Windows PowerShell)

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

### 2. Explore the data

```powershell
python python/01_data_exploration.py
```

This script prints dataset dimensions, sample rows, data types, missing-value count, class counts, and class percentages. It writes a copy to `dataset/processed/creditcard_cleaned.csv`.

### 3. Generate charts

```powershell
python python/02_data_visualization.py
```

Generated images are saved under `results/charts/`.

### 4. Run the rule-based fraud analysis

```powershell
python python/03_fraud_detection.py
```

The script reports flagged transaction counts, precision, recall, and confusion matrices. It writes the scored rows to `results/fraud_detection_results.csv`.

## Detection approach

Three exploratory rules are evaluated:

1. **Rule 1:** transaction amount above the dataset's 99.9th percentile.
2. **Rule 2:** `V14` below its 1st percentile.
3. **Rule 3:** `V10` below its 1st percentile.

The script also evaluates:
- **OR:** at least one rule fires.
- **Rule 2 AND Rule 3:** both selected indicators fire.
- **Two out of three:** at least two indicators fire.

### Reported exploratory results

The project report records the following results:
- Rule 2 AND Rule 3: precision **0.7232**, recall **0.7805**.
- OR combination: precision **0.0789**, recall **0.8537**.

These are exploratory, in-sample rule results—not evidence of production performance or an independently validated predictive model. The thresholds are calculated from the loaded dataset, so an independent train/test evaluation would be needed before making generalization claims.

## Oracle SQL

The four scripts in `oracle_sql/` cover:
- Creating a transaction table.
- Counting transactions in a rolling five-minute window.
- Identifying exact duplicate transaction records.
- Flagging a short midnight window using elapsed seconds.

Run `01_create_table.sql` first, load the CSV into the table using Oracle SQL Developer's import workflow, then run the remaining scripts. The table uses an identity-generated `transaction_id`; map the source `Time`, `V1`–`V28`, `Amount`, and `Class` fields to their corresponding columns and allow Oracle to generate the identity value.

**Important limitations:** the SQL report currently records execution as pending. The midnight query assumes the dataset's elapsed-time origin corresponds to midnight; the source `Time` field is elapsed seconds, not a real-world timestamp. Treat that query as an illustrative edge-case check unless a real timestamp origin is supplied.

## Limitations and next steps

- The raw dataset is not stored in this repository; users must obtain it separately.
- Oracle SQL scripts are prepared, but execution is not confirmed in the project report.
- The Power BI `.pbix` dashboard file is not present in this repository.
- Rule thresholds are exploratory and need independent validation.
- For a stronger evaluation, split data before threshold/model selection and report a confusion matrix, precision, recall, F1-score, and PR-AUC on a held-out set.

## Author

Anurag Mishra

GitHub: https://github.com/anuragmishra120815-cmd

## Run the interactive dashboard

The repository includes a Streamlit dashboard in `app.py`. Install the dependencies and start it locally:

```bash
pip install -r requirements.txt
streamlit run app.py
```

Upload `creditcard.csv` in the dashboard sidebar. The raw dataset is intentionally not stored in this repository.

### Deploy on Streamlit Community Cloud

1. Sign in at https://share.streamlit.io/ using GitHub.
2. Select **Create app** and choose repository `anuragmishra120815-cmd/HCL-PROJECT`.
3. Select branch `main` and main file path `app.py`.
4. Click **Deploy**.

Streamlit Cloud installs dependencies from `requirements.txt`. The dashboard will prompt for the CSV after it starts.
