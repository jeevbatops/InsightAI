import os

from dotenv import load_dotenv
from google import genai
from google.genai import types  

# Load environment variables
load_dotenv()

# Retrieve API Key

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError(
        "GEMINI_API_KEY not found. Check your .env file"
    )

# Inititalizing Gemini Client

client = genai.Client(
    api_key=api_key,
    http_options=types.HttpOptions(
        timeout=30000
    )
)

# Model Configuration

MODEL_NAME = "gemini-3.5-flash-lite"



def generate_response(prompt):

    models_to_try = [
        MODEL_NAME,
        "gemini-3.1-flash-lite"
    ]

    last_error = None

    for model in models_to_try:

        try:
            print(f"Trying model: {model}", flush=True)

            response = client.models.generate_content(
                model=model,
                contents=prompt,
                config=types.GenerateContentConfig(
                    temperature=0.3,
                    max_output_tokens=400
                )
            )

            if not response.text:
                raise RuntimeError("Empty response from Gemini.")

            return response.text

        except Exception as e:
            last_error = e
            print(f"Model failed: {e}", flush=True)

    raise RuntimeError(
        f"All Gemini models failed. Last error: {last_error}"
    )



def generate_business_insight(question, business_context):
    """
    Generate a business insight using verified analytics context.
    """

    prompt = f"""
You are InsightAI, an expert business analyst.

Answer the user's business question using ONLY the 
business context provided below.

BUSINESS CONTEXT:
{business_context}

USER QUESTION:
{question}

INSTRUCTIONS:

1. Base numerical statements strictly on the supplied context.
2. Never invent figures, trends, or business facts.
3. Use Indian Rupees (₹) for monetary values unless
   the dataset specifies another currency.
4. Clearly distinguish observed facts from hypotheses.
5. Never claim causation unless the data supports it.
6. Prioritize hypotheses that can be tested with additional data.
7. If information is missing, explicitly state what is missing.
8. Provide practical, data-driven recommendations.
9. Avoid repeating the same information in multiple sections.
10. Keep the response clear, structured, and professional.
11. Do not use LaTeX or mathematical delimiters.
12. Format all monetary values using readable currency notation.
13. Use bullet points and short paragraphs.
14. Avoid overly precise decimal values when rounding is sufficient.


Structure your answer using:
- Observation
- Analysis
- Possible explanations (if supported)
- Recommendations
- Data limitations (where relevant)
"""

    return generate_response(prompt)

def generate_conversation_response(question, business_context, chat_history):

    history_text = ""

    for message in chat_history[-10:]:
        role = message["role"].upper()
        content = message["content"]

        history_text += f"\n{role}: {content}\n"

    prompt = f"""
You are InsightAI, an intelligent business analytics assistant.

Use the following verified business context:

{business_context}

PREVIOUS CONVERSATION:
{history_text}

NEW USER QUESTION:
{question}

INSTRUCTIONS:

1. Understand the new question using the previous conversation.
2. Resolve references such as "it", "they", "that region",
   and "the previous result" using conversation history.
3. Use only the supplied business context for numerical facts.
4. Never invent figures or unsupported explanations.
5. Use Indian Rupees (₹) for monetary values.
6. Distinguish facts from hypotheses.
7. If information is unavailable, clearly explain that.
8. Keep straightforward answers concise.
9. Use detailed analysis when the question requires it.
10. Do not use LaTeX formatting.

Answer the user's latest question directly.
"""
    return generate_response(prompt)



def generate_executive_summary(business_context):

    prompt = f"""
You are InsightAI, a business analyst.

Analyze the following verified business data:

{business_context}

Write a concise executive summary covering:

1. Overall revenue and profit performance.
2. Best and weakest regions.
3. Best-performing product.
4. Important business risk.
5. Three practical recommendations.

Rules:
- Use Indian Rupees (₹).
- Use only the supplied data.
- Do not invent facts or causes.
- Distinguish observations from hypotheses.
- Keep the response between 120 and 160 words.
- Use clear headings and bullet points.
- Do not use LaTeX.
"""

    return generate_response(prompt)


