
from src.data_loader import load_csv
from src.data_analyzer import prepare_data

from src.visualizations import (
    create_region_chart,
    create_product_chart,
    create_monthly_chart
)

# Load dataset
df = load_csv("data/sample_sales.csv")

# Prepare dataset
df = prepare_data(df)

# Generate charts
region_fig = create_region_chart(df)
product_fig = create_product_chart(df)
monthly_fig = create_monthly_chart(df)

# Save charts as HTML
region_fig.write_html("reports/region_chart.html")
product_fig.write_html("reports/product_chart.html")
monthly_fig.write_html("reports/monthly_chart.html")

print("All visualizations generated successfully!")

