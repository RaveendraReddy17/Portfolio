from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

BASE = Path(__file__).resolve().parent
DATA = BASE / "Telco-Customer-Churn.csv"
OUT = BASE / "output"
CHARTS = OUT / "charts"
sns.set_theme(style="whitegrid")

def main():
    if not DATA.exists():
        raise FileNotFoundError(f"Add your permitted Telco churn CSV here: {DATA}")
    df = pd.read_csv(DATA)
    df.columns = [c.strip().lower().replace(" ", "").replace("_", "") for c in df.columns]
    required = {"tenure", "monthlycharges", "totalcharges", "churn"}
    missing = required - set(df.columns)
    if missing:
        raise ValueError(f"Missing columns: {sorted(missing)}")

    for col in ["tenure", "monthlycharges", "totalcharges"]:
        df[col] = pd.to_numeric(df[col], errors="coerce")
    df["churn"] = df["churn"].astype(str).str.strip().str.title()
    df = df.drop_duplicates()
    df["totalcharges"] = df["totalcharges"].fillna(df["totalcharges"].median())

    CHARTS.mkdir(parents=True, exist_ok=True)
    df.to_csv(OUT / "cleaned_churn_data.csv", index=False)
    summary = df.groupby("churn").agg(
        customers=("churn", "size"),
        avg_tenure=("tenure", "mean"),
        avg_monthly_charges=("monthlycharges", "mean"),
        avg_total_charges=("totalcharges", "mean")
    ).reset_index()
    summary.to_csv(OUT / "churn_summary.csv", index=False)

    charts = [
        ("count", lambda: sns.countplot(data=df, x="churn"), "Customer Count by Churn", "Churn", "Customers"),
        ("tenure", lambda: sns.histplot(data=df, x="tenure", hue="churn", bins=24, kde=True), "Tenure by Churn", "Tenure (months)", "Customers"),
        ("charges", lambda: sns.boxplot(data=df, x="churn", y="monthlycharges"), "Monthly Charges by Churn", "Churn", "Monthly charges")
    ]
    for filename, draw, title, xlabel, ylabel in charts:
        plt.figure(figsize=(8, 5))
        draw()
        plt.title(title); plt.xlabel(xlabel); plt.ylabel(ylabel)
        plt.tight_layout(); plt.savefig(CHARTS / f"{filename}.png", dpi=150); plt.close()

    print(summary.to_string(index=False))
    print(f"\nOutputs saved in {OUT}")

if __name__ == "__main__":
    main()
