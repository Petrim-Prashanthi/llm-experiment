from src import config
def calculate_cost(input_tokens, output_tokens, input_price, output_price):
    input_cost = (input_tokens / 1_000_000) * input_price
    output_cost = (output_tokens / 1_000_000) * output_price
    total_cost = input_cost + output_cost
    return total_cost

def evaluate_quality(prompt, response, score):
    if score < 1 or score > 5:
        raise ValueError("Score must be between 1 and 5.")
    return score