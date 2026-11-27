from src.config import validate_api_keys

try:
    validate_api_keys()
    print("API keys loaded successfully!")

except ValueError as e:
    print(f"Configuration error: {e}")