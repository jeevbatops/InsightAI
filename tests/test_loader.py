
from src.data_loader import (
    load_csv,
    validate_dataframe,
    get_dataset_overview
)

# Load the dataset
df = load_csv("data/sample_sales.csv")

# Validate the dataset
validate_dataframe(df)

# Generate dataset overview
overview = get_dataset_overview(df)

# Display results
print("\n--- DATASET LOADED SUCCESSFULLY ---")

print("\nFirst 5 records:")
print(df.head())

print("\nDataset Overview:")

for key, value in overview.items():
    print(f"{key}: {value}")

total_revenue = df["Revenue"].sum()

total_profit = df["Profit"].sum()

print(f"Total revenue is {total_revenue} and total profit is {total_profit}")
