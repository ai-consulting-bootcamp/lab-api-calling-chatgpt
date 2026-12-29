import json
from pathlib import Path
from dotenv import load_dotenv
from openai import OpenAI

from encode_images import encode_image_to_base64
from validate_listing import validate_listing
from cost_tracking import calculate_cost


IMAGE_DIR = Path("my_product_images/processed")

PRODUCT = {
    "id": "CUSTOM-001",
    "name": "Marc Jacobs Handbag",
    "brand": "Marc Jacobs",
    "category": "Accessories",
    "article_type": "Handbags",
    "price": None
}


PROMPT = f"""
You are an expert e-commerce copywriter.

Analyze the supplied product image or images.

PRODUCT METADATA:
{json.dumps(PRODUCT, indent=4)}

All supplied images show the same product.

Generate:
- Title: maximum 60 characters.
- Description: strictly 150-200 words.
- Aim for approximately 180 words.
- Features: exactly 6 separate items.
- SEO keywords: exactly 12 comma-separated phrases.

ACCURACY RULES:

Describe only visible or supplied information.
Do not invent material composition, dimensions,
interior compartments, model name or retail price.
Do not make claims about authenticity.
Describe hardware as gold-tone rather than real gold.
If a detail is uncertain, omit it.

Return only a valid JSON object with four keys:

- title: string
- description: string
- features: array of strings
- keywords: comma-separated string
"""


def analyze_images(client, image_paths):

    content = [
        {
            "type": "text",
            "text": PROMPT
        }
    ]

    for image_path in image_paths:

        encoded_image = encode_image_to_base64(
            str(image_path)
        )

        content.append({
            "type": "image_url",
            "image_url": {
                "url": (
                    f"data:image/jpeg;base64,"
                    f"{encoded_image}"
                ),
                "detail": "low"
            }
        })

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {
                "role": "user",
                "content": content
            }
        ],
        response_format={"type": "json_object"},
        max_completion_tokens=700
    )

    choice = response.choices[0]

    if (
        choice.finish_reason != "stop"
        or not choice.message.content
    ):
        raise ValueError("Incomplete API response")

    listing = json.loads(choice.message.content)

    validation = validate_listing(listing)

    input_tokens = response.usage.prompt_tokens
    output_tokens = response.usage.completion_tokens

    details = response.usage.prompt_tokens_details
    cached_tokens = getattr(
        details, "cached_tokens", 0
    ) or 0

    cost = calculate_cost(
        input_tokens,
        output_tokens,
        cached_tokens
    )

    return {
        "image_count": len(image_paths),
        "images": [
            path.name for path in image_paths
        ],
        "listing": listing,
        "validation": validation,
        "description_words": len(
            listing["description"].split()
        ),
        "input_tokens": input_tokens,
        "output_tokens": output_tokens,
        "cached_tokens": cached_tokens,
        "estimated_cost_usd": cost
    }


if __name__ == "__main__":

    load_dotenv(".env")

    client = OpenAI(
        timeout=60,
        max_retries=0
    )

    experiments = {
        "single_image": [
            IMAGE_DIR / "IMG_0319.jpg"
        ],
        "multi_image": [
            IMAGE_DIR / "IMG_0319.jpg",
            IMAGE_DIR / "IMG_0320.jpg",
            IMAGE_DIR / "IMG_0321.jpg"
        ]
    }

    for paths in experiments.values():
        for path in paths:
            if not path.is_file():
                raise FileNotFoundError(path)

    output_dir = Path("outputs")
    output_dir.mkdir(exist_ok=True)

    results = {}

    for name, paths in experiments.items():

        print(f"\nPROCESSING: {name.upper()}")

        result = analyze_images(client, paths)

        results[name] = result

        print("Images:", result["image_count"])
        print("Title:", result["listing"]["title"])
        print("Features:", result["listing"]["features"])
        print("Description words:", result["description_words"])
        print("Validation:", result["validation"])
        print("Input tokens:", result["input_tokens"])
        print("Output tokens:", result["output_tokens"])
        print(
            f"Estimated cost: "
            f"${result['estimated_cost_usd']:.6f}"
        )

        with open(
            output_dir / "multi_image_comparison.json",
            "w"
        ) as file:
            json.dump(results, file, indent=4)

    print("\nMULTI-IMAGE ANALYSIS COMPLETE")

    total_cost = sum(
        result["estimated_cost_usd"]
        for result in results.values()
    )

    print(f"Estimated total cost: ${total_cost:.6f}")