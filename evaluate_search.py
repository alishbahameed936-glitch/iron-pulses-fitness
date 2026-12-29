
import json
from pathlib import Path

from search import SemanticSearch, load_products


def load_test_queries():
    """Load queries and expected products."""
    path = Path("test_queries.json")

    if not path.exists():
        raise FileNotFoundError("test_queries.json not found!")

    with open(path, "r", encoding="utf-8") as file:
        return json.load(file)


def evaluate_search():
    # Load products and initialize search engine
    products = load_products()
    engine = SemanticSearch(products)

    # Load test queries
    test_queries = load_test_queries()

    total_expected = 0
    total_found = 0

    print("\nIRONPULSE FITNESS - SEARCH RELEVANCE REPORT")
    print("=" * 65)

    for test in test_queries:

        query = test["query"]
        expected = set(test["expected_products"])

        # Run search and get top 5 products
        results = engine.search(query, k=5)

        # Extract product names
        actual_names = {
            product["name"] for product, score in results
        }

        # Check expected products in top 5
        found = expected.intersection(actual_names)

        found_count = len(found)
        expected_count = len(expected)

        score = (
            found_count / expected_count * 100
            if expected_count else 0
        )

        total_expected += expected_count
        total_found += found_count

        print("\nQuery:", query)
        print("Expected products:", ", ".join(sorted(expected)))
        print("Found products:", ", ".join(sorted(found)) or "None")
        print("Relevant products:", f"{found_count}/{expected_count}")
        print("Relevance Score:", f"{score:.1f}%")
        print("-" * 65)

    # Calculate overall relevance
    overall_score = (
        total_found / total_expected * 100
        if total_expected else 0
    )

    print("\nFINAL RESULTS")
    print("=" * 65)
    print("Total queries:", len(test_queries))
    print("Expected products:", total_expected)
    print("Relevant products found:", total_found)
    print("Overall Relevance Score:", f"{overall_score:.2f}%")
    print("=" * 65)


if __name__ == "__main__":
    evaluate_search()
