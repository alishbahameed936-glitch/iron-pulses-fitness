
import json

with open("products.json", "r", encoding="utf-8") as file:
    products = json.load(file)

print("IRONPULSE FITNESS STORE")
print("========================")
print("Total Products:", len(products))
print("========================")

for product in products:
    print("Name:", product["name"])
    print("Category:", product["category"])
    print("Description:", product["description"])
    print("Price: Rs.", product["price"])
    print("Tags:", ", ".join(product["tags"]))
    print("------------------------")
