
"""Meaning-based product search for IronPulse Fitness."""

import json
import sys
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
        products = json.load(file)

    return products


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


class SemanticSearch:

    def __init__(self, products):
        self.products = products
        self.model = SentenceTransformer(MODEL_NAME)

        product_descriptions = [
            product_text(product) for product in products
        ]

        self.vectors = self.model.encode(
            product_descriptions,
            normalize_embeddings=True
        )

    def search(self, query, k=5):
        if not query.strip():
            return []

        query_vector = self.model.encode(
            [query],
            normalize_embeddings=True
        )[0]

        scores = self.vectors @ query_vector

        top_indices = np.argsort(-scores)[:k]

        return [
            (self.products[i], float(scores[i]))
            for i in top_indices
        ]


if __name__ == "__main__":

    products = load_products()
    engine = SemanticSearch(products)

    query = " ".join(sys.argv[1:])

    if not query:
        query = "something for gym workout"

    print("\nIRONPULSE FITNESS - SEMANTIC PRODUCT SEARCH")
    print("-" * 50)
    print("Search:", query)
    print("-" * 50)

    for product, score in engine.search(query):
        print(f"\nProduct: {product['name']}")
        print(f"Category: {product['category']}")
        print(f"Price: {product['price']}")
        print(f"Similarity: {score:.3f}")
        print(f"Description: {product['description']}")
