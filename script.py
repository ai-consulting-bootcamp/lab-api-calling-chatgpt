
# ============================================================
# AUTOMATED PRODUCT LISTING GENERATOR
# Ironhack Lab
# ============================================================

# STEP 1: IMPORT LIBRARIES

from pathlib import Path
from dotenv import load_dotenv
from openai import OpenAI
from datasets import load_dataset
import pandas as pd
import base64
import os
import json


# ============================================================
# STEP 2: LOAD API KEY AND INITIALISE OPENAI CLIENT
# ============================================================

env_path = Path(__file__).with_name("API.env")

loaded = load_dotenv(env_path, override=True)
api_key = os.getenv("OPENAI_API_KEY")

if not api_key:
    raise ValueError("OPENAI_API_KEY was not loaded. Check API.env.")

client = OpenAI(api_key=api_key)

print("OpenAI client initialised:", client is not None)
print("API.env file found:", env_path.exists())
print("Environment file loaded:", loaded)


# ============================================================
# STEP 3: LOAD PRODUCT DATASET
# ============================================================

print("\nLoading product dataset...")

dataset = load_dataset(
    "ashraq/fashion-product-images-small",
    split="train[:100]"
)

products_df = pd.DataFrame(dataset)

print("Successfully loaded", len(products_df), "products")
print("Available columns:", products_df.columns.tolist())

images_dir = Path(__file__).with_name("product_images")
images_dir.mkdir(exist_ok=True)


# ============================================================
# STEP 4: IMAGE ENCODING FUNCTION
# ============================================================

def encode_image_to_base64(image_path):
    """Encode an image file to a Base64 string."""

    with open(image_path, "rb") as img_file:
        encoded = base64.b64encode(
            img_file.read()
        ).decode("utf-8")

    return encoded


# ============================================================
# STEP 5: PRODUCT LISTING PROMPT FUNCTION
# Based on Ironhack Code 3
# ============================================================

def create_product_listing_prompt(
    product_name,
    price,
    category,
    additional_info=None
):
    """Create a prompt for generating product listings."""

    price_info = (
        f"- Price: ${price:.2f}"
        if price is not None
        else ""
    )

    prompt = f"""You are an expert e-commerce copywriter.
Analyze the product image and create a compelling product listing.

Product Information:
- Name: {product_name}
{price_info}
- Category: {category}
{f'- Additional Info: {additional_info}' if additional_info else ''}

Please create a professional product listing that includes:

1. Product Title (catchy, SEO-friendly, 60 characters max)

2. Product Description (detailed, 150-200 words)
   - Highlight key features and benefits
   - Use persuasive language
   - Include relevant details visible in the image

3. Key Features (5-7 items)

4. SEO Keywords (10-15 relevant keywords)

Format your response as valid JSON only.
Do not include Markdown code fences or any text outside the JSON.

Use this structure:

{{
    "title": "Product title here",
    "description": "Full description here",
    "features": ["Feature 1", "Feature 2"],
    "keywords": "keyword1, keyword2"
}}

Be specific about what you see in the image.
Mention colors, materials, design elements,
and any distinctive features.
Do not invent product specifications that are not provided."""

    return prompt


# ============================================================
# STEP 6: FUNCTION TO GENERATE ONE PRODUCT LISTING
# ============================================================

def generate_product_listing(product):

    product_id = product["id"]
    product_name = product["productDisplayName"]

    print("\n" + "=" * 50)
    print("PROCESSING PRODUCT:", product_name)
    print("Product ID:", product_id)
    print("=" * 50)

    # Save product image
    image_path = images_dir / f"{product_id}.jpg"

    product["image"].save(image_path, format="JPEG")

    print("Image saved:", image_path)

    # Encode image
    encoded_image = encode_image_to_base64(image_path)

    print("Image encoded successfully")

    # Prepare product information
    additional_info = (
        f"Type: {product['articleType']}, "
        f"Colour: {product['baseColour']}, "
        f"Gender: {product['gender']}, "
        f"Usage: {product['usage']}, "
        f"Season: {product['season']}"
    )

    # The dataset does not provide product prices.
    # Therefore, we leave the price empty rather than invent one.
    test_prompt = create_product_listing_prompt(
        product_name=product_name,
        price=None,
        category=product["masterCategory"],
        additional_info=additional_info
    )

    # Send image and prompt to OpenAI
    response = client.responses.create(
        model="gpt-4o",
        input=[
            {
                "role": "user",
                "content": [
                    {
                        "type": "input_text",
                        "text": test_prompt
                    },
                    {
                        "type": "input_image",
                        "image_url": (
                            f"data:image/jpeg;base64,{encoded_image}"
                        )
                    }
                ]
            }
        ]
    )

    # Extract generated response
    generated_listing = response.output_text

    # Remove Markdown code fences if present
    cleaned_output = generated_listing.strip()

    if cleaned_output.startswith("```"):
        lines = cleaned_output.splitlines()
        lines = lines[1:]

        if lines and lines[-1].strip() == "```":
            lines = lines[:-1]

        cleaned_output = "\n".join(lines).strip()

    # Parse JSON response
    listing_data = json.loads(cleaned_output)

    # Check that all required fields exist
    required_fields = [
        "title",
        "description",
        "features",
        "keywords"
    ]

    for field in required_fields:
        if field not in listing_data:
            raise ValueError(
                f"Generated listing is missing field: {field}"
            )

    # Save generated listing
    output_path = Path(__file__).with_name(
        f"product_listing_{product_id}.json"
    )

    with open(output_path, "w", encoding="utf-8") as file:
        json.dump(
            listing_data,
            file,
            indent=4,
            ensure_ascii=False
        )

    print("\nPRODUCT LISTING GENERATED SUCCESSFULLY")
    print("Product:", product_name)
    print("Title:", listing_data["title"])
    print("Features:", len(listing_data["features"]))
    print("Saved to:", output_path)
    print("File exists:", output_path.exists())

    return output_path


# ============================================================
# STEP 7: PROCESS THREE PRODUCTS
# ============================================================

print("\nStarting multiple product processing...")

# We process the first three products in the dataset.
# Existing listings are skipped to avoid duplicate API calls.

products_to_process = products_df.head(3)

successful_files = []
failed_products = []
skipped_products = []

for index, product in products_to_process.iterrows():

    product_id = product["id"]

    output_path = Path(__file__).with_name(
        f"product_listing_{product_id}.json"
    )

    # Skip products that already have a saved listing
    if output_path.exists():

        print("\nSkipping existing listing:")
        print("Product:", product["productDisplayName"])
        print("File:", output_path)

        skipped_products.append(str(product_id))
        successful_files.append(str(output_path))

        continue

    # Generate listing and handle individual failures
    try:

        saved_file = generate_product_listing(product)

        successful_files.append(str(saved_file))

    except Exception as e:

        print("\nPRODUCT PROCESSING FAILED")
        print("Product:", product["productDisplayName"])
        print("Product ID:", product_id)
        print("Error:", str(e))

        failed_products.append({
            "product_id": str(product_id),
            "product_name": str(product["productDisplayName"]),
            "error": str(e)
        })


# ============================================================
# STEP 8: SAVE ERROR LOG
# ============================================================

error_log_path = Path(__file__).with_name(
    "product_listing_errors.json"
)

with open(error_log_path, "w", encoding="utf-8") as file:
    json.dump(
        failed_products,
        file,
        indent=4,
        ensure_ascii=False
    )


# ============================================================
# STEP 9: FINAL PROCESSING SUMMARY
# ============================================================

print("\n" + "=" * 50)
print("PRODUCT LISTING PROCESSING SUMMARY")
print("=" * 50)

print("Products selected:", len(products_to_process))
print("Successful listings:", len(successful_files))
print("Already existing listings skipped:", len(skipped_products))
print("Failed products:", len(failed_products))

print("\nSaved product listing files:")

for file_path in successful_files:
    print(file_path)

print("\nError log saved to:", error_log_path)

if failed_products:
    print("\nSome products failed. Check the error log.")
else:
    print("\nAll three product listings are available!")

print("\nPROCESSING COMPLETED")
