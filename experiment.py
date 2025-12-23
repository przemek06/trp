from conversation import run_conversation
import os
import json

ENTITIES_DIR = "entities"

def load_entities():
    entities = []

    if not os.path.exists(ENTITIES_DIR):
        raise FileNotFoundError(f"Entities directory '{ENTITIES_DIR}' not found")

    for filename in os.listdir(ENTITIES_DIR):
        if filename.endswith('.json'):
            filepath = os.path.join(ENTITIES_DIR, filename)

            with open(filepath, 'r', encoding='utf-8') as f:
                entity = json.load(f)
                entities.append(entity)

    return entities

def run_experiment():
    entities = load_entities()

    categories = set(entity['category'] for entity in entities)

    results = {}
    detailed_results = {}
    histories = []

    for category in categories:
        results[category] = 0

    for entity in entities:
        result, history = run_conversation(entity)

        detailed_results[entity['name']] = result
        results[entity['category']] += result
        histories.append((entity['name'], history))

    return results, detailed_results, histories