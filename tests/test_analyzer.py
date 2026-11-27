
from src.data_loader import load_csv
from src.data_analyzer import (
    prepare_data,
    calculate_kpis,
    revenue_by_region,
    revenue_by_product,
    monthly_revenue,
    loss_making_transactions
)

# Load dataset
df = load_csv("data/sample_sales.csv")

# Prepare dataset
df = prepare_data(df)

# Calculate KPIs
print("\n--- BUSINESS KPIs ---")
print(calculate_kpis(df))

# Regional analysis
print("\n--- REVENUE BY REGION ---")
print(revenue_by_region(df))

# Product analysis
print("\n--- REVENUE BY PRODUCT ---")
print(revenue_by_product(df))

# Monthly analysis
print("\n--- MONTHLY REVENUE ---")
print(monthly_revenue(df))

# Loss-making transactions
print("\n--- LOSS-MAKING TRANSACTIONS ---")
print(loss_making_transactions(df))
