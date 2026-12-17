# Telecom Customer Churn Analysis

**Goal:** Analyze churn status against tenure, monthly charges, total charges, contract type, and service attributes to identify customer segments for further retention investigation.

**Stack:** Python, Pandas, NumPy, Matplotlib, Seaborn.

## Dataset
Put a Telco Customer Churn CSV file in this folder named `Telco-Customer-Churn.csv`. Expected columns include `tenure`, `MonthlyCharges`, `TotalCharges`, and `Churn`. The script normalizes column names and validates required fields. Obtain data from a public source whose licence permits your use; do not upload private customer data.

## Run
```bash
pip install -r requirements.txt
python churn_analysis.py
```

Outputs are written to `output/`: cleaned CSV, churn summary, and charts for churn count, tenure distribution, and monthly charges.

The script performs data type conversion, duplicate removal, missing-value handling for total charges, grouped summaries, and visualization. It describes patterns, not causal effects.
