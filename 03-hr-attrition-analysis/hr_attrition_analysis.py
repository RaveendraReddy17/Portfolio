from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

BASE = Path(__file__).resolve().parent
OUT = BASE / "output"
sns.set_theme(style="whitegrid")

def make_data(n=1000, seed=17):
    rng = np.random.default_rng(seed)
    dept = rng.choice(["Sales", "Technology", "Human Resources"], n)
    tenure = rng.integers(0, 16, n)
    satisfaction = rng.integers(1, 5, n)
    age = rng.integers(21, 61, n)
    # Illustrative sampling relationship only; not a predictive model.
    probability = np.clip(.34 - tenure * .012 - (satisfaction - 1) * .035, .04, .45)
    left = rng.binomial(1, probability)
    return pd.DataFrame({
        "employee_id": [f"E{i:04d}" for i in range(1, n + 1)],
        "department": dept, "age": age, "years_at_company": tenure,
        "job_satisfaction": satisfaction,
        "attrition": np.where(left == 1, "Yes", "No")
    })

def main():
    OUT.mkdir(exist_ok=True)
    df = make_data()
    df.to_csv(OUT / "synthetic_hr_data.csv", index=False)
    dept = df.groupby("department").agg(
        employees=("employee_id", "count"),
        attrition_rate_pct=("attrition", lambda s: 100 * (s == "Yes").mean())
    ).reset_index()
    tenure = df.groupby("years_at_company").agg(
        employees=("employee_id", "count"),
        attrition_rate_pct=("attrition", lambda s: 100 * (s == "Yes").mean())
    ).reset_index()
    dept.to_csv(OUT / "department_attrition.csv", index=False)
    tenure.to_csv(OUT / "tenure_attrition.csv", index=False)

    plt.figure(figsize=(8, 5))
    sns.barplot(data=dept, x="department", y="attrition_rate_pct")
    plt.title("Attrition by Department (Synthetic)"); plt.ylabel("Attrition rate (%)")
    plt.tight_layout(); plt.savefig(OUT / "attrition_by_department.png", dpi=150); plt.close()

    plt.figure(figsize=(8, 5))
    sns.lineplot(data=tenure, x="years_at_company", y="attrition_rate_pct", marker="o")
    plt.title("Attrition by Tenure (Synthetic)"); plt.ylabel("Attrition rate (%)")
    plt.tight_layout(); plt.savefig(OUT / "attrition_by_tenure.png", dpi=150); plt.close()

    plt.figure(figsize=(8, 5))
    sns.countplot(data=df, x="job_satisfaction", hue="attrition")
    plt.title("Satisfaction and Attrition (Synthetic)"); plt.tight_layout()
    plt.savefig(OUT / "satisfaction_vs_attrition.png", dpi=150); plt.close()

    print(f"Sample employees: {len(df)}")
    print(f"Overall sample attrition: {(df.attrition == 'Yes').mean() * 100:.2f}%")
    print(dept.to_string(index=False))
    print(f"Outputs: {OUT}")

if __name__ == "__main__":
    main()
