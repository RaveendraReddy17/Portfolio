from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

BASE = Path(__file__).resolve().parent
OUT = BASE / "output"

def sample_data(n=1500, seed=17):
    rng = np.random.default_rng(seed)
    dates = pd.date_range("2025-01-01", "2025-12-31")
    df = pd.DataFrame({
        "order_date": rng.choice(dates, n),
        "category": rng.choice(["Technology", "Furniture", "Office Supplies"], n),
        "region": rng.choice(["North", "South", "East", "West"], n),
        "quantity": rng.integers(1, 8, n),
        "unit_price": rng.uniform(8, 450, n).round(2),
        "discount": rng.choice([0, .05, .10, .15, .20], n)
    })
    df["revenue"] = (df.quantity * df.unit_price * (1 - df.discount)).round(2)
    df["profit"] = (df.revenue * rng.uniform(.08, .32, n)).round(2)
    return df.sort_values("order_date")

def main():
    OUT.mkdir(exist_ok=True)
    df = sample_data()
    df.to_csv(OUT / "synthetic_retail_sales.csv", index=False)
    df["month"] = df.order_date.dt.to_period("M").astype(str)
    monthly = df.groupby("month", as_index=False).agg(revenue=("revenue", "sum"), profit=("profit", "sum"), orders=("order_date", "count"))
    category = df.groupby("category", as_index=False).agg(revenue=("revenue", "sum"), profit=("profit", "sum"))
    category["profit_margin_pct"] = (100 * category.profit / category.revenue).round(2)
    region = df.groupby("region", as_index=False).profit.sum()
    monthly.to_csv(OUT / "monthly_kpis.csv", index=False)
    category.to_csv(OUT / "category_performance.csv", index=False)
    region.to_csv(OUT / "regional_profit.csv", index=False)

    for x, y, title, filename, kind in [
        (monthly.month, monthly.revenue, "Monthly Revenue (Synthetic)", "monthly_revenue.png", "line"),
        (category.category, category.revenue, "Revenue by Category (Synthetic)", "category_revenue.png", "bar"),
        (region.region, region.profit, "Profit by Region (Synthetic)", "regional_profit.png", "bar")
    ]:
        plt.figure(figsize=(9, 5))
        if kind == "line": plt.plot(x, y, marker="o")
        else: plt.bar(x, y)
        plt.title(title); plt.ylabel("Amount"); plt.xticks(rotation=35); plt.tight_layout()
        plt.savefig(OUT / filename, dpi=150); plt.close()

    total_revenue, total_profit = df.revenue.sum(), df.profit.sum()
    print(f"Orders: {len(df):,}")
    print(f"Revenue: {total_revenue:,.2f}")
    print(f"Profit: {total_profit:,.2f}")
    print(f"Profit margin: {100 * total_profit / total_revenue:.2f}%")
    print(f"Outputs: {OUT}")

if __name__ == "__main__":
    main()
