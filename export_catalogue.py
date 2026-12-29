import csv
import json
from pathlib import Path

from quality_scoring import score_listing


with open("outputs/first_listing.json", "r") as file:
    first_listing = json.load(file)

with open("outputs/batch_listings.json", "r") as file:
    batch_listings = json.load(file)


all_listings = [first_listing] + batch_listings

catalogue = []


for record in all_listings:

    product = record["product"]
    listing = record["listing"]

    assessment = score_listing(listing)

    if assessment["needs_review"]:
        continue

    catalogue.append({
        "product_id": product["id"],
        "sku": f"LAB-{product['id']}",
        "original_name": product["name"],
        "title": listing["title"],
        "description": listing["description"],
        "category": product["category"],
        "price": product["price"],
        "currency": "USD",
        "price_is_simulated": True,
        "features": " | ".join(listing["features"]),
        "keywords": listing["keywords"],
        "image_path": product["image_path"],
        "quality_score": assessment["score"],
        "status": "draft",
        "human_review_required": True
    })


output_dir = Path("outputs")
output_dir.mkdir(exist_ok=True)


with open(output_dir / "product_catalogue.json", "w") as file:
    json.dump(catalogue, file, indent=4)


if catalogue:

    with open(
        output_dir / "product_catalogue.csv",
        "w",
        newline="",
        encoding="utf-8"
    ) as file:

        writer = csv.DictWriter(
            file,
            fieldnames=list(catalogue[0].keys())
        )

        writer.writeheader()
        writer.writerows(catalogue)


print("CATALOGUE EXPORT COMPLETE")
print("Products exported:", len(catalogue))
print("Status: Draft - human review required")