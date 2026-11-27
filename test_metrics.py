from src.metrics import calculate_cost,evaluate_quality


cost = calculate_cost(10000, 5000,0.50, 2.00)
print("Total Cost:", cost)

quality_score = evaluate_quality("What is the capital of France?", "The capital of France is Paris.", 4)
print("Quality Score:", quality_score)

try:
    quality_score_invalid = evaluate_quality("What is the capital of France?", "The capital of France is Paris.", 6)
except ValueError as e:
    print("Error:", e)

try:
    quality_score_invalid = evaluate_quality("What is the capital of France?", "The capital of France is Paris.", 0)
except ValueError as e:
    print("Error:", e)