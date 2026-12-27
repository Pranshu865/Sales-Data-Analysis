from pathlib import Path

import pandas as pd

# Load the sample sales dataset.
df = pd.read_csv(Path(__file__).with_name("sales_data.csv"))
df["Revenue"] = df["Quantity"] * df["Price"]

print(df)
print("Total Revenue:", df["Revenue"].sum())

best_product = df.loc[df["Quantity"].idxmax()]
print("Best selling product:", best_product["Product"])
print("Quantity Sold:", best_product["Quantity"])

# Include all products tied for the highest revenue.
highest_revenue = df["Revenue"].max()
top_products = df.loc[df["Revenue"] == highest_revenue, "Product"]
print("Top Revenue Products:", ", ".join(top_products))
print("Highest Revenue:", highest_revenue)
