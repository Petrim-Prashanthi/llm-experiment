from src.providers.gemini_provider import generate_response

response, input_tokens, output_tokens = generate_response(
    "Explain what an LLM is in simple terms."
)

print("Response:", response)
print("Input Tokens:", input_tokens)
print("Output Tokens:", output_tokens)