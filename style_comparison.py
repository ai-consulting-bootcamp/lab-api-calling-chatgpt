import json
from pathlib import Path
from dotenv import load_dotenv
from openai import OpenAI, OpenAIError

from generate_listing import generate_product_listing
from validate_listing import validate_listing


load_dotenv(".env")
client = OpenAI(timeout=60, max_retries=0)


with open(".cache/products/products.json", "r") as file:
    products = json.load(file)


sample = products[0]

styles = ["formal", "casual"]

results = []
usage_log = []
errors = []


for style in styles:

    print("\nGENERATING STYLE:", style.upper())

    try:
        listing = generate_product_listing(
            client,
            sample,
            tone=style,
            language_level="simple",
            target_audience="general shoppers",
            usage_log=usage_log
        )

        checks = validate_listing(listing)

        results.append({
            "product_id": sample["id"],
            "product_name": sample["name"],
            "tone": style,
            "listing": listing,
            "validation": checks,
            "validation_passed": all(checks.values())
        })

        print("Title:", listing["title"])
        print("Validation:", all(checks.values()))

    except (OpenAIError, OSError, ValueError, KeyError, TypeError) as error:

        errors.append({
            "tone": style,
            "error_type": type(error).__name__
        })

        print("Error:", type(error).__name__)


total_cost = sum(
    record["estimated_cost_usd"]
    for record in usage_log
)

total_tokens = sum(
    record["total_tokens"]
    for record in usage_log
)


summary = {
    "total_tokens": total_tokens,
    "estimated_total_cost_usd": total_cost,
    "requests_with_usage": len(usage_log),
    "requests": usage_log,
    "errors": errors
}


output_dir = Path("outputs")
output_dir.mkdir(exist_ok=True)

with open(output_dir / "style_comparison.json", "w") as file:
    json.dump(results, file, indent=4)

with open(output_dir / "cost_report.json", "w") as file:
    json.dump(summary, file, indent=4)


print("\nSTYLE COMPARISON COMPLETE")
print("Listings generated:", len(results))
print("Total recorded tokens:", total_tokens)
print(f"Estimated total cost: ${total_cost:.6f}")

if usage_log:
    average_cost = total_cost / len(usage_log)

    print(
        f"Estimated cost for 1000 similar requests: "
        f"${average_cost * 1000:.4f}"
    )