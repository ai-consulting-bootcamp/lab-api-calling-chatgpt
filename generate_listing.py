import json
from pathlib import Path
from dotenv import load_dotenv
from openai import OpenAI

from encode_images import encode_image_to_base64
from create_prompt import create_product_listing_prompt
from cost_tracking import calculate_cost


def generate_product_listing(
    client,
    product,
    tone="professional",
    language_level="simple",
    target_audience="general shoppers",
    usage_log=None,
    retry_feedback=""
):

    encoded_image = encode_image_to_base64(
        product["image_path"]
    )

    prompt = create_product_listing_prompt(
        product,
        tone=tone,
        language_level=language_level,
        target_audience=target_audience
    )
    if retry_feedback:
        prompt += "\n\nREVISION REQUIREMENTS:\n"
        prompt += retry_feedback
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {
                "role": "user",
                "content": [
                    {
                        "type": "text",
                        "text": prompt
                    },
                    {
                        "type": "image_url",
                        "image_url": {
                            "url": f"data:image/jpeg;base64,{encoded_image}",
                            "detail": "low"
                        }
                    }
                ]
            }
        ],
        response_format={"type": "json_object"},
        max_completion_tokens=700
    )

    # Track actual token usage
    if usage_log is not None and response.usage is not None:

        input_tokens = response.usage.prompt_tokens
        output_tokens = response.usage.completion_tokens

        details = response.usage.prompt_tokens_details
        cached_tokens = getattr(details, "cached_tokens", 0) or 0

        cost = calculate_cost(
            input_tokens,
            output_tokens,
            cached_tokens
        )

        usage_log.append({
            "product_id": product["id"],
            "tone": tone,
            "input_tokens": input_tokens,
            "output_tokens": output_tokens,
            "cached_tokens": cached_tokens,
            "total_tokens": response.usage.total_tokens,
            "estimated_cost_usd": cost
        })

        print("Input tokens:", input_tokens)
        print("Output tokens:", output_tokens)
        print(f"Estimated cost: ${cost:.6f}")

    choice = response.choices[0]

    if choice.finish_reason != "stop" or not choice.message.content:
        raise ValueError("Incomplete or unavailable API response")

    listing = json.loads(choice.message.content)

    return listing


if __name__ == "__main__":

    load_dotenv(".env")
    client = OpenAI(timeout=60, max_retries=0)

    with open(".cache/products/products.json", "r") as file:
        products = json.load(file)

    sample = products[0]
    usage_log = []

    print("Processing:", sample["name"])

    listing = generate_product_listing(
        client,
        sample,
        usage_log=usage_log
    )

    print(json.dumps(listing, indent=4))

    output_dir = Path("outputs")
    output_dir.mkdir(exist_ok=True)

    result = {
        "product": sample,
        "model": "gpt-4o-mini",
        "listing": listing,
        "usage": usage_log
    }

    with open(output_dir / "first_listing.json", "w") as file:
        json.dump(result, file, indent=4)

    print("\nAPI request successful!")
    print("Listing saved to outputs/first_listing.json")