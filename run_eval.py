"""Run the 12-question evaluation and print each route and answer."""

import getpass
import os

from eval_cases import EVAL_CASES
from graph_core import build_graph, create_llm, run_turn
from rag_core import build_vector_store


def main() -> None:
    api_key = os.environ.get("GOOGLE_API_KEY") or os.environ.get("GEMINI_API_KEY")
    if not api_key:
        api_key = getpass.getpass("Gemini API key (input hidden): ").strip()
    if not api_key:
        raise SystemExit("A Gemini API key is required to run the evaluation.")

    graph = build_graph(create_llm(api_key), build_vector_store(api_key))
    correct_routes = 0

    for number, case in enumerate(EVAL_CASES, 1):
        history = []
        setup_question = case.get("setup_question")
        if setup_question:
            _, _, history = run_turn(graph, history, setup_question)

        answer, info, _ = run_turn(graph, history, case["question"])
        route_ok = info["route"] == case["expected_route"]
        correct_routes += int(route_ok)
        print(f"\n{number}. {case['type']}")
        print(f"Question: {case['question']}")
        print(f"Expected route: {case['expected_route']} | Actual route: {info['route']}")
        print(f"Route match: {'yes' if route_ok else 'no'}")
        print(f"Answer: {answer}")
        if info["sources"]:
            print("Sources: " + ", ".join(sorted({item['source'] for item in info["sources"]})))
        if info["steps"]:
            print(f"Agent steps: {len(info['steps'])}")

    print(f"\nRoute accuracy: {correct_routes}/{len(EVAL_CASES)}")
    print("Review each answer and source manually, then record results in eval.md.")


if __name__ == "__main__":
    main()
