
import time

from src.data_loader import load_csv
from src.context_builder import build_business_context
from src.ai_engine import generate_executive_summary

print("1. Loading dataset...", flush=True)
df = load_csv("data/sample_sales.csv")

print("2. Building business context...", flush=True)
context = build_business_context(df)

print("3. Sending request to Gemini...", flush=True)

start = time.perf_counter()

summary = generate_executive_summary(context)

elapsed = time.perf_counter() - start

print(f"4. Gemini responded in {elapsed:.2f} seconds.", flush=True)
print("\nEXECUTIVE SUMMARY\n")
print(summary)
