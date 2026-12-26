
"""Hybrid product search with caching for IronPulse Fitness."""

import json
import sys
import re
from pathlib import Path

import numpy as np
from sentence_transformers import SentenceTransformer

MODEL_NAME = "all-MiniLM-L6-v2"


def load_products():
    """Load products from Task 1 catalogue."""
    path = Path("products.json")

    if not path.exists():
        raise FileNotFoundError("products.json not found!")

    with open(path, "r", encoding="utf-8") as file:
        return json.load(file)


def product_text(product):
    """Combine product details into searchable text."""
    tags = product.get("tags", [])

    if isinstance(tags, list):
        tags = ", ".join(tags)

    return (
        f"{product.get('name', '')}. "
        f"Category: {product.get('category', '')}. "
        f"{product.get('description', '')}. "
        f"Tags: {tags}"
    )


def get_keywords(text):
    """Extract useful keywords from text."""
    stop_words = {
        "the", "a", "an", "for", "to", "my",
        "and", "or", "with", "of", "in", "is",
        "something", "help"
    }

    words = re.findall(r"\b[a-z0-9]+\b", text.lower())

    return set(words) - stop_words


class SemanticSearch:

    def __init__(self, products):
        self.products = products
        self.model = SentenceTransformer(MODEL_NAME)

        product_descriptions = [
            product_text(product) for product in products
        ]

        self.product_keywords = [
            get_keywords(description)
            for description in product_descriptions
        ]

        self.vectors = self.model.encode(
            product_descriptions,
            normalize_embeddings=True
        )

        # Simple in-memory search cache
        self.cache = {}

    def search(self, query, k=5):

        if not query.strip():
            return []

        # Check cache first
        cache_key = (query.lower().strip(), k)

        if cache_key in self.cache:
            print("Cache hit! Returning saved results.")
            return self.cache[cache_key]

        print("Cache miss! Calculating new search results.")

        # Semantic search
        query_vector = self.model.encode(
            [query],
            normalize_embeddings=True
        )[0]

        semantic_scores = self.vectors @ query_vector

        # Keyword search
        query_keywords = get_keywords(query)

        keyword_scores = []

        for product_words in self.product_keywords:

            if query_keywords:
                matches = query_keywords.intersection(product_words)

                score = len(matches) / len(query_keywords)
            else:
                score = 0.0

            keyword_scores.append(score)

        # Hybrid ranking
        results = []

        for i, product in enumerate(self.products):

            semantic_score = float(semantic_scores[i])

            # Convert cosine similarity to a 0-1 scale
            semantic_score = (semantic_score + 1) / 2

            keyword_score = keyword_scores[i]

            final_score = (
                0.4 * keyword_score +
                0.6 * semantic_score
            )

            results.append((product, final_score))

        # Sort by highest combined score
        results.sort(
            key=lambda item: item[1],
            reverse=True
        )

        results = results[:k]

        # Save results in cache
        self.cache[cache_key] = results

        return results


if __name__ == "__main__":

    products = load_products()
    engine = SemanticSearch(products)

    query = " ".join(sys.argv[1:])

    if not query:
        query = "something for gym workout"

    print("\nIRONPULSE FITNESS - HYBRID PRODUCT SEARCH")
    print("-" * 50)
    print("Search:", query)
    print("-" * 50)

    for product, score in engine.search(query):

        print(f"\nProduct: {product['name']}")
        print(f"Category: {product['category']}")
        print(f"Price: {product['price']}")
        print(f"Hybrid Score: {score:.3f}")
        print(f"Description: {product['description']}")
