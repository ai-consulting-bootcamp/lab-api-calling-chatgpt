import json
from pathlib import Path
from dotenv import load_dotenv
from openai import OpenAI, OpenAIError

from generate_listing import generate_product_listing
from quality_scoring import score_listing


load_dotenv(".env")
client = OpenAI(timeout=60, max_retries=0)


with open(".cache/products/products.json", "r") as file:
    products = json.load(file)

with open("outputs/style_comparison.json", "r") as file:
    original_results = json.load(file)


products_by_id = {
    product["id"]: product
    for product in products
}

reports = []
usage_log = []


for result in original_results:

    original_score = score_listing(result["listing"])

    if not original_score["needs_review"]:
        continue

    print("\nREGENERATING:", result["tone"].upper())

    product = products_by_id[result["product_id"]]

    feedback = (
        f"Previous failed checks: "
        f"{original_score['failed_checks']}. "
        f"Previous description word count: "
        f"{original_score['description_words']}. "
        "Correct all failed requirements. "
        "Write three paragraphs of 60-65 words each. "
        "Do not invent unsupported product details."
    )

    report = {
        "tone": result["tone"],
        "original_assessment": original_score
    }

    try:
        improved_listing = generate_product_listing(
            client,
            product,
            tone=result["tone"],
            usage_log=usage_log,
            retry_feedback=feedback
        )

        new_score = score_listing(improved_listing)

        report["regenerated_listing"] = improved_listing
        report["new_assessment"] = new_score

        print("Previous score:", original_score["score"])
        print("New score:", new_score["score"])
        print("Description words:", new_score["description_words"])
        print("Needs review:", new_score["needs_review"])

    except (OpenAIError, OSError, ValueError, KeyError, TypeError) as error:

        report["error_type"] = type(error).__name__

    reports.append(report)


total_cost = sum(
    record["estimated_cost_usd"]
    for record in usage_log
)

output_dir = Path("outputs")
output_dir.mkdir(exist_ok=True)

with open(output_dir / "regeneration_report.json", "w") as file:
    json.dump({
        "results": reports,
        "usage": usage_log,
        "estimated_total_cost_usd": total_cost
    }, file, indent=4)


print("\nREGENERATION COMPLETE")
print(f"Estimated total cost: ${total_cost:.6f}")