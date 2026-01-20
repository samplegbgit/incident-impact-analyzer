import json
from analyzer.graph import DependencyGraph
from analyzer.impact import analyze

def load_graph():
    with open("data/services.json") as f:
        return json.load(f)

if __name__ == "__main__":
    graph_data = load_graph()
    graph = DependencyGraph(graph_data)

    failed = input("Enter failed service: ").strip()
    affected = graph.blast_radius(failed)

    result = analyze(failed, affected)

    print("\n--- INCIDENT REPORT ---")
    print("Failed Service:", result["failed_service"])
    print("Affected Services:", ", ".join(result["affected_services"]) or "None")
    print("Severity Level:", result["severity"])
