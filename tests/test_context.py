
from src.data_loader import load_csv
from src.context_builder import build_business_context

# Load the sample dataset
df = load_csv("data/sample_sales.csv")

# Build the AI context
context = build_business_context(df)

# Display the generated context
print(context)
