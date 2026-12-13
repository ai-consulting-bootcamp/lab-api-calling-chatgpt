
import os
import json
import time
import base64

from pathlib import Path
from io import BytesIO

import pandas as pd
from PIL import Image

from dotenv import load_dotenv
from datasets import load_dataset

from openai import (
    OpenAI,
    AuthenticationError,
    RateLimitError,
    APIConnectionError,
    APITimeoutError,
    APIStatusError,
    BadRequestError
)


# ==========================================
# 1. CONFIGURATION
# ==========================================

load_dotenv()

API_KEY = os.getenv("OPENAI_API_KEY")

if not API_KEY:
    raise ValueError(
        "OPENAI_API_KEY not found in .env"
    )

client = OpenAI(
    api_key=API_KEY,
    max_retries=0,
    timeout=60.0
)

MODEL = "gpt-4.1-mini"
NUM_PRODUCTS = 3
MAX_ATTEMPTS = 3

BASE_DIR = Path(__file__).resolve().parent

IMAGES_DIR = BASE_DIR / "product_images"

OUTPUT_FILE = (
    BASE_DIR / "generated_product_listings.json"
)

IMAGES_DIR.mkdir(exist_ok=True)


# ==========================================
# 2. LOAD DATASET
# ==========================================

def load_products():

    print("\nLoading HuggingFace dataset...")

    dataset = load_dataset(
        "ashraq/fashion-product-images-small",
        split=f"train[:{NUM_PRODUCTS}]"
    )

    products_df = dataset.to_pandas()

    print(f"Loaded {len(products_df)} products.")

    print("\nDataset columns:")
    print(products_df.columns.tolist())

    return products_df


# ==========================================
# 3. SAVE PRODUCT IMAGES
# ==========================================

def save_product_images(products_df):

    image_paths = []

    for index, row in products_df.iterrows():

        image_data = row["image"]

        # Handle HuggingFace image dictionaries
        if isinstance(image_data, dict):

            if image_data.get("bytes") is not None:

                image = Image.open(
                    BytesIO(image_data["bytes"])
                )

            elif image_data.get("path") is not None:

                image = Image.open(
                    image_data["path"]
                )

            else:

                raise ValueError(
                    f"Image data missing for product {index}"
                )

        else:

            image = image_data

        # Convert image to RGB
        image = image.convert("RGB")

        # Save image
        image_path = (
            IMAGES_DIR / f"product_{index}.jpg"
        )

        image.save(
            image_path,
            format="JPEG"
        )

        image_paths.append(str(image_path))

        print(f"Saved image {index + 1}")

    products_df["image_path"] = image_paths

    print("\nProduct images saved successfully!")

    return products_df


# ==========================================
# 4. ENCODE IMAGE TO BASE64
# ==========================================

def encode_image_to_base64(image_path):

    with open(image_path, "rb") as image_file:

        encoded = base64.b64encode(
            image_file.read()
        ).decode("utf-8")

    return encoded


# ==========================================
# 5. CREATE PRODUCT PROMPT
# ==========================================

def create_product_listing_prompt(
    product_name,
    category,
    additional_info=None
):

    additional = (
        f"- Additional Info: {additional_info}"
        if additional_info else ""
    )

    prompt = f"""
You are an expert e-commerce copywriter.

Analyze the product image and create a compelling
e-commerce product listing.

Product Information:
- Name: {product_name}
- Category: {category}
{additional}

Create a professional product listing containing:

1. Product title: maximum 60 characters.
2. Product description: 150-200 words.
3. Key features: 5-7 bullet points.
4. SEO keywords: 10-15 relevant keywords.

Return only valid JSON with this structure:

{{
    "title": "Product title",
    "description": "Product description",
    "features": ["Feature 1", "Feature 2"],
    "keywords": ["keyword1", "keyword2"]
}}

Do not invent product specifications.
Use only information visible in the image
and available in the metadata.

Return valid JSON without Markdown code blocks.
"""

    return prompt


# ==========================================
# 6. GENERATE PRODUCT LISTING
# ==========================================

def generate_product_listing_safe(
    product_row,
    max_attempts=MAX_ATTEMPTS
):

    product_name = str(
        product_row["productDisplayName"]
    )

    product_id = str(product_row["id"])

    try:

        image_path = product_row["image_path"]

        if not os.path.exists(image_path):

            raise FileNotFoundError(image_path)

        # Product metadata
        additional_info = (
            f"Gender: {product_row['gender']}, "
            f"Color: {product_row['baseColour']}, "
            f"Season: {product_row['season']}, "
            f"Usage: {product_row['usage']}"
        )

        prompt = create_product_listing_prompt(
            product_name,
            product_row["articleType"],
            additional_info
        )

        # Encode image
        encoded_image = encode_image_to_base64(
            image_path
        )

        image_url = (
            f"data:image/jpeg;base64,{encoded_image}"
        )

        # API request with retries
        for attempt in range(max_attempts):

            try:

                print(
                    f"\nProcessing: {product_name} "
                    f"({attempt + 1}/{max_attempts})"
                )

                response = client.responses.create(
                    model=MODEL,
                    input=[
                        {
                            "role": "user",
                            "content": [
                                {
                                    "type": "input_text",
                                    "text": prompt
                                },
                                {
                                    "type": "input_image",
                                    "image_url": image_url,
                                    "detail": "high"
                                }
                            ]
                        }
                    ]
                )

                # Parse JSON response
                listing = json.loads(
                    response.output_text
                )

                # Validate JSON structure
                if not isinstance(listing, dict):

                    raise ValueError(
                        "Response must be a JSON object"
                    )

                required_fields = [
                    "title",
                    "description",
                    "features",
                    "keywords"
                ]

                for field in required_fields:

                    if field not in listing:

                        raise ValueError(
                            f"Missing JSON field: {field}"
                        )

                if not isinstance(listing["title"], str):

                    raise ValueError(
                        "Title must be a string"
                    )

                if not isinstance(
                    listing["description"], str
                ):

                    raise ValueError(
                        "Description must be a string"
                    )

                if not isinstance(
                    listing["features"], list
                ):

                    raise ValueError(
                        "Features must be a list"
                    )

                if not isinstance(
                    listing["keywords"], list
                ):

                    raise ValueError(
                        "Keywords must be a list"
                    )

                # Add product metadata
                listing["product_id"] = product_id

                listing["product_name"] = product_name

                listing["category"] = str(
                    product_row["articleType"]
                )

                print("Product listing generated successfully!")

                return listing

            # Temporary API errors
            except (
                RateLimitError,
                APIConnectionError,
                APITimeoutError,
                APIStatusError
            ) as error:

                if isinstance(error, APIStatusError):

                    if (
                        error.status_code < 500
                        and error.status_code != 429
                    ):

                        raise

                if attempt == max_attempts - 1:

                    raise

                wait_time = 2 ** attempt

                print(
                    f"Temporary API error: {error}"
                )

                print(
                    f"Retrying in {wait_time} seconds..."
                )

                time.sleep(wait_time)

    except AuthenticationError:

        error_message = "Invalid API authentication"

    except BadRequestError as error:

        error_message = f"Invalid API request: {error}"

    except FileNotFoundError:

        error_message = "Image file not found"

    except (json.JSONDecodeError, ValueError) as error:

        error_message = f"Invalid response: {error}"

    except Exception as error:

        error_message = str(error)

    print(
        f"\nProduct failed: {product_name}"
    )

    print(
        f"Error: {error_message}"
    )

    return {
        "product_id": product_id,
        "product_name": product_name,
        "error": error_message
    }


# ==========================================
# 7. PROCESS MULTIPLE PRODUCTS
# ==========================================

def process_products(products_df):

    results = []

    total_products = len(products_df)

    for index, row in products_df.iterrows():

        print(
            f"\nProduct {index + 1}/{total_products}"
        )

        listing = generate_product_listing_safe(
            row
        )

        results.append(listing)

        if index < total_products - 1:

            print("Waiting before next product...")

            time.sleep(2)

    return results


# ==========================================
# 8. SAVE JSON RESULTS
# ==========================================

def save_results(results):

    with open(
        OUTPUT_FILE,
        "w",
        encoding="utf-8"
    ) as file:

        json.dump(
            results,
            file,
            indent=4,
            ensure_ascii=False
        )

    print(
        f"\nResults saved to: {OUTPUT_FILE}"
    )


# ==========================================
# 9. GENERATE FINAL REPORT
# ==========================================

def print_summary(results):

    successful = [
        item for item in results
        if "error" not in item
    ]

    failed = [
        item for item in results
        if "error" in item
    ]

    total = len(results)

    print("\n" + "=" * 45)

    print("FINAL PROCESSING REPORT")

    print("=" * 45)

    print("Total products:", total)

    print("Successful:", len(successful))

    print("Failed:", len(failed))

    if total > 0:

        success_rate = (
            len(successful) / total
        ) * 100

        print(
            f"Success rate: {success_rate:.1f}%"
        )

    print("=" * 45)


# ==========================================
# 10. MAIN PROGRAM
# ==========================================

def main():

    print("\nSTARTING PRODUCT LISTING GENERATOR")

    # Load dataset
    products_df = load_products()

    # Save images
    products_df = save_product_images(
        products_df
    )

    # Generate listings
    results = process_products(
        products_df
    )

    # Save JSON
    save_results(results)

    # Print summary
    print_summary(results)

    print("\nPROGRAM COMPLETED!")


# ==========================================
# EXECUTE PROGRAM
# ==========================================

if __name__ == "__main__":

    main()
