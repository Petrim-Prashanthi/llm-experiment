from google import genai
from google.genai import types
from src.config import gemini_api_key

client = genai.Client(api_key=gemini_api_key)

def generate_response(prompt):
    response = client.models.generate_content(
        model="gemini-3.8-flash",
        contents=prompt,
        config=types.GenerateContentConfig(
                max_output_tokens=1000,
                thinking_config=types.ThinkingConfig(
                thinking_level=types.ThinkingLevel.LOW
            )
        )
    )
    return (
            response.text,
            response.usage_metadata.prompt_token_count,
            response.usage_metadata.candidates_token_count, 
    )
    
