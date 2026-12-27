# Sales Data Analysis

A beginner-friendly sales analysis project using Python and Pandas.

## Features
- Load a sample sales dataset from CSV.
- Calculate revenue (quantity × price).
- Identify the best-selling product by quantity.
- Find all products tied for highest revenue.
- Generate and save revenue bar and pie charts.

## Files
- `sales_analysis.py`: analysis script
- `sales_data.csv`: sample sales data
- `requirements.txt`: Python dependencies
- `revenue_bar_chart.png` and `revenue_pie_chart.png`: generated charts

## Run locally
```bash
python -m pip install -r requirements.txt
python sales_analysis.py
```
## Visualizations

### Revenue by Product
![Revenue Bar Chart](revenue_bar_chart.png)

### Revenue Contribution by Product
![Revenue Pie Chart](revenue_pie_chart.png)

## Results
- Total revenue: ₹12,75,000
- Best seller by quantity: Mouse (40 units)
- Highest revenue: Laptop and Phone (₹5,00,000 each)

The dataset is synthetic and intended for learning.
