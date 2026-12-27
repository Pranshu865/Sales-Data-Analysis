from pathlib import Path

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Keep input and output files beside this script.
project_dir = Path(__file__).resolve().parent
df = pd.read_csv(project_dir / "sales_data.csv")

# Calculate revenue.
df["Revenue"] = df["Quantity"] * df["Price"]

# Display sales data and business insights.
print("\n--- SALES DATA ---")
print(df)
print("\nTotal Revenue:", df["Revenue"].sum())

best_product = df.loc[df["Quantity"].idxmax()]
print("Best Selling Product:", best_product["Product"])

highest_revenue = df["Revenue"].max()
top_products = df.loc[df["Revenue"] == highest_revenue, "Product"]
print("Top Revenue Products:", ", ".join(top_products))

# Create and save the charts.
sns.set_style("whitegrid")

plt.figure(figsize=(10, 6))
sns.barplot(
    data=df,
    x="Product",
    y="Revenue",
    hue="Product",
    palette="viridis",
    legend=False,
)
plt.title("Revenue by Product")
plt.xlabel("Product")
plt.ylabel("Revenue (₹)")
plt.tight_layout()
plt.savefig(project_dir / "revenue_bar_chart.png", dpi=300)
plt.show()

plt.figure(figsize=(8, 8))
plt.pie(
    df["Revenue"],
    labels=df["Product"],
    autopct="%1.1f%%",
    startangle=90,
)
plt.title("Revenue Contribution by Product")
plt.tight_layout()
plt.savefig(project_dir / "revenue_pie_chart.png", dpi=300)
plt.show()
