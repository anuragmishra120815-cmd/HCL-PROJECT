# Credit Card Transaction and Fraud Pattern Analysis

**Project:** HCL Training Project  
**Author:** Anurag Mishra  
**Domain:** Financial Data Analytics and Fraud Pattern Analysis

## 1. Introduction

Credit-card fraud creates financial losses and reduces trust in digital payments. This project explores transaction data and applies transparent, rule-based indicators to identify potentially suspicious transactions. Python is used for data exploration, visualization, and rule evaluation, while Oracle SQL scripts demonstrate transaction-level analysis.

## 2. Objectives

- Understand the structure and quality of the transaction dataset.
- Compare legitimate and fraudulent transaction patterns.
- Develop three rule-based fraud indicators.
- Combine indicators and evaluate precision and recall.
- Prepare SQL analyses for velocity, duplicate records, and a midnight-window check.
- Present findings through charts and a Power BI dashboard.

## 3. Dataset

The project uses the Credit Card Fraud Detection dataset.

| Item | Value |
|---|---:|
| Total transactions | 284,807 |
| Legitimate transactions (Class 0) | 284,315 |
| Fraudulent transactions (Class 1) | 492 |
| Number of columns | 31 |
| Target column | Class |

The dataset is highly imbalanced, with fraudulent transactions representing a small fraction of all records.

## 4. Tools and Technologies

- Python 3
- pandas and NumPy
- Matplotlib and Seaborn
- scikit-learn metrics
- Oracle SQL / SQL Developer
- Power BI Desktop

## 5. Methodology

1. Load and inspect the CSV dataset.
2. Review dimensions, data types, missing values, and class distribution.
3. Generate charts comparing transaction classes and transaction amounts.
4. Define three exploratory rules using transaction amount and anonymized PCA features.
5. Combine the rules using OR, AND, and two-out-of-three logic.
6. Evaluate flagged transactions using precision, recall, and confusion matrices.
7. Prepare Oracle SQL scripts for velocity analysis, duplicate detection, and time-window analysis.

## 6. Rule-Based Fraud Indicators

- **Rule 1 — High amount:** flags transactions above the 99.9th percentile of the Amount column.
- **Rule 2 — V14 outlier:** flags transactions below the 1st percentile of V14.
- **Rule 3 — V10 outlier:** flags transactions below the 1st percentile of V10.

The combinations evaluated are:
- **OR:** at least one of the three rules is triggered.
- **Rule 2 AND Rule 3:** both V14 and V10 indicators are triggered.
- **Two out of three:** at least two indicators are triggered.

## 7. Reported Results

The exploratory project report records these combined-rule results:

| Rule combination | Precision | Recall |
|---|---:|---:|
| Rule 2 AND Rule 3 | 0.7232 | 0.7805 |
| OR combination | 0.0789 | 0.8537 |

The AND combination is more selective in the reported evaluation, while the OR combination identifies a larger share of fraud cases at the cost of more false positives.

These are exploratory, in-sample results. They should not be interpreted as independent test-set performance or production fraud-detection accuracy. The current Python script derives percentile thresholds from the complete loaded dataset. A separate holdout evaluation is needed to measure generalization reliably.

## 8. Visualization

The Python visualization script generates:
- Normal versus fraudulent transaction counts.
- Transaction amount distribution by class.
- Transaction amount comparison between normal and fraudulent transactions.

Generated charts are stored in results/charts/.

## 9. Oracle SQL Analysis

The repository contains four SQL scripts:

1. 01_create_table.sql — creates the transaction table.
2. 02_velocity_checks.sql — counts transactions in a rolling five-minute window.
3. 03_duplicate_detection.sql — identifies duplicate transaction records using ROW_NUMBER().
4. 04_midnight_testing.sql — demonstrates a five-minute window based on elapsed seconds.

**Execution status:** SQL execution is not confirmed in the project materials. The scripts are prepared for execution after the dataset is loaded into the Oracle table.

**Time-field caveat:** the source Time field represents elapsed seconds. The midnight-window script assumes the elapsed-time origin corresponds to midnight; it is illustrative unless a real timestamp origin is known.

## 10. Power BI

The project materials describe a dashboard with transaction totals, fraud and normal transaction counts, fraud percentage, and amount comparisons. The Power BI .pbix file is not included in this GitHub repository, so the dashboard artifact cannot be independently reviewed from this repository.

## 11. Conclusion

This project demonstrates an exploratory fraud-analysis workflow combining Python-based data inspection, rule-based pattern detection, performance metrics, visualizations, and prepared Oracle SQL queries. It highlights the trade-off between precision and recall when combining fraud indicators and provides a foundation for further validation.

## 12. Future Improvements

- Evaluate thresholds on a held-out test set.
- Add F1-score and precision-recall AUC to the evaluation.
- Validate SQL scripts against an Oracle database and document sample outputs.
- Include the Power BI project file and dashboard screenshots, if available and permitted.
- Record reproducible environment and dataset provenance details.
