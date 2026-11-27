
from src.ai_engine import generate_response

prompt = """
Explain Business Intelligence using a retail
company as an example.

Cover:
1. What BI means.
2. Why companies use it.
3. Three practical applications.
"""

answer = generate_response(prompt)

print("\n========== GEMINI RESPONSE ==========\n")
print(answer)
print("\n=====================================")
