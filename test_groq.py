from src.providers.groq_provider import generate_response

prompt = "Explain what an LLM is in simple terms."

try:
    response,input_tokens,output_tokens = generate_response(prompt)
    print("Groq Response:")
    print("Response:", response)
    print("Input Tokens:", input_tokens)
    print("Output Tokens:", output_tokens)

except Exception as e:
    print(f"API Error: {e}")
    

