from src.experiment import run_experiment
from src.metrics import evaluate_quality
from src.results import save_results

def test_run_experiment():
    experiment_type = "ambiguous"
    prompt = """
Is Python better than Java?

Give your answer and explain your reasoning.
"""
    gemini_result,gemini_input_tokens,gemini_output_tokens,groq_result,groq_input_tokens,groq_output_tokens,gemini_time, groq_time, gemini_cost, groq_cost,gemini_status, groq_status,gemini_quality_score, groq_quality_score = run_experiment(prompt)

    print("Gemini Result:", gemini_result)
    print("Gemini Input Tokens:", gemini_input_tokens)
    print("Gemini Output Tokens:", gemini_output_tokens)
    print("Groq Result:", groq_result)
    print("Groq Input Tokens:", groq_input_tokens)
    print("Groq Output Tokens:", groq_output_tokens)
    print("Gemini Time:", gemini_time)
    print("Groq Time:", groq_time)
    if gemini_cost is not None:
        print(f"Gemini Cost: ${gemini_cost:.6f}")
    else:
        print("Gemini Cost: Not Available")
    if groq_cost is not None:
        print(f"Groq Cost: ${groq_cost:.6f}")
    else:
        print("Groq Cost: Not Available")
    
    print("Gemini Status:", gemini_status)
    if gemini_status == "success":
            gemini_score = int(input("Enter Gemini quality score (1-5): "))
            gemini_quality_score = evaluate_quality(prompt, gemini_result, gemini_score)
    print("Groq Status:", groq_status)
    if groq_status == "success":
            groq_score = int(input("Enter Groq quality score (1-5): "))
            groq_quality_score = evaluate_quality(prompt, groq_result, groq_score)
    
    print("Gemini Quality Score:", gemini_quality_score)
    print("Groq Quality Score:", groq_quality_score)
    fieldnames = [
    "experiment_type",
    "model",
    "prompt",
    "response",
    "input_tokens",
    "output_tokens",
    "response_time",
    "estimated_cost",
    "status",
    "quality_score"
]

    results = []
    results.append({
    "experiment_type": experiment_type,
    "model": "Gemini",
    "prompt": prompt,
    "response": gemini_result,
    "input_tokens": gemini_input_tokens,
    "output_tokens": gemini_output_tokens,
    "response_time": gemini_time,
    "estimated_cost": gemini_cost,
    "status": gemini_status,
    "quality_score": gemini_quality_score
})
    results.append({
    "experiment_type": experiment_type,
    "model": "Groq",
    "prompt": prompt,
    "response": groq_result,
    "input_tokens": groq_input_tokens,
    "output_tokens": groq_output_tokens,
    "response_time": groq_time,
    "estimated_cost": groq_cost,
    "status": groq_status,
    "quality_score": groq_quality_score
})
    save_results(results, fieldnames)
test_run_experiment()
