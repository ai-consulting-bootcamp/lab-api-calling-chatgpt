import json
import time
from pathlib import Path
from dotenv import load_dotenv
from openai import OpenAI, OpenAIError

from generate_listing import generate_product_listing
from validate_listing import validate_listing


load_dotenv(".env")
client = OpenAI(timeout=60, max_retries=0)


with open(".cache/products/products.json", "r") as file:
    products = json.load(file)


results = []
errors = []

# Process three additional products
for product in products[1:4]:

    print("\nProcessing:", product["name"])

    try:
        listing = generate_product_listing(client, product)

        checks = validate_listing(listing)
        passed = all(checks.values())

        result = {
            "product": product,
            "model": "gpt-4o-mini",
            "listing": listing,
            "validation": checks,
            "validation_passed": passed
        }

        results.append(result)

        if passed:
            print("Validation: PASS")
        else:
            print("Validation: NEEDS REVIEW")

    except (OpenAIError, OSError, ValueError, KeyError, TypeError) as error:

        errors.append({
            "product_id": product["id"],
            "product_name": product["name"],
            "error_type": type(error).__name__
        })

        print("Processing failed:", type(error).__name__)

    time.sleep(1)


# Save batch results
output_dir = Path("outputs")
output_dir.mkdir(exist_ok=True)

with open(output_dir / "batch_listings.json", "w") as file:
    json.dump(results, file, indent=4)

with open(output_dir / "batch_errors.json", "w") as file:
    json.dump(errors, file, indent=4)


print("\nBATCH PROCESSING COMPLETE")
print("Products generated:", len(results))
print("Validation passed:", sum(
    result["validation_passed"] for result in results
))
print("Errors:", len(errors))