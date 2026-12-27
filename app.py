from pathlib import Path

import pandas as pd
import matplotlib.pyplot as plt
import streamlit as st

# Page settings
st.set_page_config(
    page_title="Sales Analysis Dashboard",
    page_icon="📊",
    layout="wide",
)

# Load dataset
df = pd.read_csv(Path(__file__).resolve().parent / "sales_data.csv")
df["Revenue"] = df["Quantity"] * df["Price"]

# Dashboard title
st.title("📊 Sales Analysis Dashboard")
st.write("Interactive Sales Data Analysis using Python")

# Product filter
st.sidebar.header("Filters")
selected_products = st.sidebar.multiselect(
    "Select Products",
    options=df["Product"].unique(),
    default=df["Product"].unique(),
)
df = df[df["Product"].isin(selected_products)]

# Key metrics
total_revenue = df["Revenue"].sum()
total_quantity = df["Quantity"].sum()
best_product = (
    df.loc[df["Quantity"].idxmax(), "Product"] if not df.empty else "N/A"
)

col1, col2, col3 = st.columns(3)
col1.metric("Total Revenue", f"₹{total_revenue:,.0f}")
col2.metric("Units Sold", f"{total_quantity:,}")
col3.metric("Best Selling Product", best_product)

st.divider()

# Revenue bar chart
st.subheader("Revenue by Product")
if not df.empty:
    st.bar_chart(df.set_index("Product")["Revenue"])
else:
    st.info("Select at least one product to display the charts.")

# Revenue pie chart
st.subheader("Revenue Contribution")
if not df.empty:
    fig, ax = plt.subplots(figsize=(7, 5))
    ax.pie(
        df["Revenue"],
        labels=df["Product"],
        autopct="%1.1f%%",
        startangle=90,
    )
    ax.axis("equal")
    st.pyplot(fig)
    plt.close(fig)

# Sales data table
st.subheader("Sales Data")
st.dataframe(df, use_container_width=True)

# Download filtered data
csv_data = df.to_csv(index=False).encode("utf-8")
st.download_button(
    label="Download filtered sales data",
    data=csv_data,
    file_name="filtered_sales_data.csv",
    mime="text/csv",
)
