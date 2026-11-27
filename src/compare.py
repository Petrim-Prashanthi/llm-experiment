import csv

RESULTS_FILE = "results/experiment_results.csv"

def load_results():
    with open(RESULTS_FILE, mode="r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        return list(reader)

def compare_models(rows):
    models = {}

    for row in rows:
        model = row["model"]

        if model not in models:
            models[model] = []

        models[model].append(row)

    return models

def calculate_success_rate(records):
    total_runs = len(records)
    successful_runs = sum(
        1 for row in records if row["status"] == "success"
    )

    return (successful_runs / total_runs) * 100 if total_runs else 0

def calculate_average(records, field):
    values = [
        float(row[field])
        for row in records
        if row["status"] == "success" and row[field] not in ("", None)
    ]

    return sum(values) / len(values) if values else 0

def print_comparison(models):
    for model, records in models.items():
        print(f"\n{model}")
        print(f"Success rate: {calculate_success_rate(records):.1f}%")
        print(f"Average response time: {calculate_average(records, 'response_time'):.2f} seconds")
        print(f"Average estimated cost: ${calculate_average(records, 'estimated_cost'):.6f}")
        print(f"Average quality score: {calculate_average(records, 'quality_score'):.2f}/5")


if __name__ == "__main__":
    rows = load_results()
    models = compare_models(rows)
    print_comparison(models)