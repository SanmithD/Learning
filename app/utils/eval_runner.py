from app.services.orchestrator import handle_steps_request
from app.services.memory_service import exact_match

dataset = [
    {
        "query": "what is your name ?",
        "expected": "Sanmith Devadiga"
    }
]

for sample in dataset:
    response = handle_steps_request(sample["query"], "test")

    score = exact_match(response, sample["expected"])

    print({
        "query": sample["query"],
        "response": response,
        "score": score
    })