
from src.data_loader import load_csv
from src.report_generator import (
    create_chart_directory,
    create_region_chart,
    create_product_chart,
    create_monthly_chart
)

df = load_csv("data/sample_sales.csv")

create_chart_directory()

charts = [
    create_region_chart(df),
    create_product_chart(df),
    create_monthly_chart(df)
]

for chart in charts:
    print("Generated:", chart)

print("\nAll three PDF charts generated successfully!")
