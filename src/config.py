import os
from dotenv import load_dotenv

load_dotenv()

# Pricing per 1 million tokens (USD)

gemini_input_price = 0.75
gemini_output_price = 3.75

groq_input_price = 0.15
groq_output_price = 0.60

gemini_api_key = os.getenv("GEMINI_API_KEY")
groq_api_key = os.getenv("GROQ_API_KEY")

def validate_api_keys():
    if not gemini_api_key:
        raise ValueError("GEMINI_API_KEY is required.")
    if not groq_api_key:
        raise ValueError("GROQ_API_KEY is required.")

