from groq import Groq
from src.config import groq_api_key

client = Groq(api_key=groq_api_key)

def generate_response(prompt):
    response = client.chat.completions.create(
        messages=[{"role": "user", "content": prompt}],
        model = "openai/gpt-oss-120b",
        max_tokens=500

    )
    return ( response.choices[0].message.content,
             response.usage.prompt_tokens,
             response.usage.completion_tokens)