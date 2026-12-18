
import json

products = []

items = [
    {
        "name": "Resistance Bands",
        "category": "Gym Equipment",
        "description": "Flexible resistance bands for strength training and workouts.",
        "price": 1200,
        "tags": ["fitness", "strength", "exercise"]
    },
    {
        "name": "Yoga Mat",
        "category": "Yoga",
        "description": "Comfortable non-slip mat for yoga and stretching.",
        "price": 2500,
        "tags": ["yoga", "mat", "exercise"]
    },
    {
        "name": "Gym Gloves",
        "category": "Accessories",
        "description": "Comfortable gloves for better grip during weightlifting.",
        "price": 1500,
        "tags": ["gloves", "gym", "grip"]
    },
    {
        "name": "Protein Shaker",
        "category": "Accessories",
        "description": "Portable shaker bottle for mixing protein drinks.",
        "price": 900,
        "tags": ["shaker", "bottle", "protein"]
    },
    {
        "name": "Knee Support",
        "category": "Support Gear",
        "description": "Supportive knee sleeve for gym training and exercise.",
        "price": 1800,
        "tags": ["knee", "support", "protection"]
    },
    {
        "name": "Gym Bag",
        "category": "Bags",
        "description": "Spacious sports bag for carrying gym clothes and accessories.",
        "price": 3500,
        "tags": ["bag", "gym", "travel"]
    },
    {
        "name": "Dumbbell Set",
        "category": "Gym Equipment",
        "description": "Weight training dumbbells for home workouts.",
        "price": 5000,
        "tags": ["weights", "strength", "training"]
    },
    {
        "name": "Skipping Rope",
        "category": "Cardio",
        "description": "Lightweight skipping rope for cardio and fitness training.",
        "price": 700,
        "tags": ["cardio", "rope", "exercise"]
    },
    {
        "name": "Wrist Wraps",
        "category": "Support Gear",
        "description": "Wrist support wraps for weightlifting workouts.",
        "price": 1100,
        "tags": ["wrist", "support", "lifting"]
    },
    {
        "name": "Sports Water Bottle",
        "category": "Accessories",
        "description": "Reusable water bottle for staying hydrated during exercise.",
        "price": 1000,
        "tags": ["water", "bottle", "hydration"]
    },
    {
        "name": "Foam Roller",
        "category": "Recovery",
        "description": "Foam roller for muscle recovery and stretching.",
        "price": 2200,
        "tags": ["recovery", "muscle", "massage"]
    },
    {
        "name": "Ankle Support",
        "category": "Support Gear",
        "description": "Ankle support sleeve for added stability during exercise.",
        "price": 1300,
        "tags": ["ankle", "support", "protection"]
    }
]

sizes = ["Small", "Medium", "Large", "XL", "Premium"]

for item in items:
    for size in sizes:
        product = {
            "name": item["name"] + " - " + size,
            "category": item["category"],
            "description": item["description"],
            "price": item["price"],
            "tags": item["tags"] + [size.lower()]
        }
        products.append(product)

with open("products.json", "w", encoding="utf-8") as file:
    json.dump(products, file, indent=4)

print("Success! Products generated:", len(products))
print("Products saved in products.json")

