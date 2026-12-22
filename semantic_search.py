
import json
from pathlib import Path
from sentence_transformers import SentenceTransformer, util

# Load products from JSON file
BASE_DIR = Path(__file__).resolve().parent
PRODUCT_FILE = BASE_DIR / "products.json"

with open(PRODUCT_FILE, "r", encoding="utf-8") as file:
    products = json.load(file)

# Load AI embedding model
print("Loading AI model...")
model = SentenceTransformer("all-MiniLM-L6-v2")

# Prepare product information for semantic search
product_texts = []

for product in products:
    text = (
        product["name"] + " " +
        product["category"] + " " +
        product["description"] + " " +
        " ".join(product["tags"])
    )
    product_texts.append(text)

# Convert products into embeddings
print("Creating product embeddings...")
product_embeddings = model.encode(
    product_texts,
    convert_to_tensor=True
)

print("Semantic search is ready!")


# Search products by meaning
def semantic_search(query, top_k=5):

    query_embedding = model.encode(
        query,
        convert_to_tensor=True
    )

    scores = util.cos_sim(
        query_embedding,
        product_embeddings
    )[0]

    best_matches = scores.argsort(descending=True)[:top_k]

    results = []

    for index in best_matches:
        product = products[index.item()]

        results.append({
            "name": product["name"],
            "category": product["category"],
            "price": product["price"],
            "score": round(scores[index].item(), 3)
        })

    return results


# Run search
if __name__ == "__main__":

    print("\nWelcome to IronPulse Semantic Search!")

    while True:

        query = input("\nWhat are you looking for? ")

        if query.lower() == "exit":
            print("Goodbye!")
            break

        if not query.strip():
            print("Please enter a search query.")
            continue

        results = semantic_search(query)

        print("\nSearch Results:")

        for product in results:
            print("-----------------------------")
            print("Name:", product["name"])
            print("Category:", product["category"])
            print("Price: Rs.", product["price"])
            print("Similarity Score:", product["score"])
