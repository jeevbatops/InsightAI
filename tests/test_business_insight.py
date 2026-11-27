from src.data_loader import load_csv
from src.context_builder import build_business_context
from src.ai_engine import generate_business_insight

# Load dataset
df = load_csv("data/sample_sales.csv")

# Build verified context
context = build_business_context(df)

# Ask a business Question
question = "Why is the North region underperforming?"

#Generate AI insight
answer = generate_business_insight(question, context)

print("\n INSIGHT AI BUSINESS ANALYTICS \n")
print(answer)
