
from datasets import load_dataset

print("Loading product dataset...")

dataset = load_dataset(
    "ashraq/fashion-product-images-small",
    split="train[:20]"
)

print("Total products:", len(dataset))
print("Dataset columns:", dataset.column_names)

# Inspect the first product
sample = dataset[0]

print("\nFirst product:")
print("ID:", sample["id"])
print("Name:", sample["productDisplayName"])
print("Category:", sample["masterCategory"])
print("Article type:", sample["articleType"])
print("Colour:", sample["baseColour"])
print("Image size:", sample["image"].size)


# Save product images and metadata
import json
from pathlib import Path

data_dir = Path(".cache/products")
images_dir = data_dir / "images"
images_dir.mkdir(parents=True, exist_ok=True)

products = []

for item in dataset:
    product_id = item["id"]
    image_path = images_dir / f"{product_id}.jpg"

    item["image"].convert("RGB").save(image_path)

    product = {
        "id": product_id,
        "name": item["productDisplayName"],
        "category": item["masterCategory"],
        "article_type": item["articleType"],
        "colour": item["baseColour"],
        "price": 29.99,
        "currency": "USD",
        "price_is_simulated": True,
        "image_path": str(image_path)
    }

    products.append(product)

with open(data_dir / "products.json", "w") as file:
    json.dump(products, file, indent=4)

print("\nDataset prepared successfully!")
print("Products saved:", len(products))
