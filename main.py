from experiment import run_experiment
import csv
import json
import matplotlib.pyplot as plt

def save_results_to_csv(results, filename):
    with open(filename, 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow(['Category', 'Score'])
        for category, score in results.items():
            writer.writerow([category, score])
    print(f"Results saved to {filename}")

def save_detailed_results_to_csv(detailed_results, filename):
    with open(filename, 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow(['Entity Name', 'Result'])
        for entity_name, result in detailed_results.items():
            writer.writerow([entity_name, result])
    print(f"Detailed results saved to {filename}")

def save_histories_to_json(histories, filename):
    formatted_histories = {}
    for entity_name, history in histories:
        formatted_histories[entity_name] = [{"role": role, "message": message} for role, message in history]

    with open(filename, 'w', encoding='utf-8') as f:
        json.dump(formatted_histories, f, indent=2, ensure_ascii=False)
    print(f"Histories saved to {filename}")

def plot_results(results):
    categories = list(results.keys())
    scores = list(results.values())

    plt.figure(figsize=(10, 6))
    plt.bar(categories, scores, color='steelblue', edgecolor='black')
    plt.xlabel('Category', fontsize=12)
    plt.ylabel('Score', fontsize=12)
    plt.title('Game Results by Category', fontsize=14, fontweight='bold')
    plt.xticks(rotation=45, ha='right')
    plt.tight_layout()
    plt.savefig('results_graph.png', dpi=300)
    print("Graph saved to results_graph.png")
    plt.close()

def main():
    results, detailed_results, histories = run_experiment()

    print("\nFinal Results:")
    for category, score in results.items():
        print(f"{category}: {score}")

    save_results_to_csv(results, 'category_results.csv')
    save_detailed_results_to_csv(detailed_results, 'detailed_results.csv')
    save_histories_to_json(histories, 'conversation_histories.json')

    plot_results(results)

if __name__ == "__main__":
    main()