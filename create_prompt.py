import json


def create_product_listing_prompt(
    product,
    tone="professional",
    language_level="simple",
    target_audience="general shoppers"
):
    prompt = f"""
You are an expert e-commerce copywriter.
WRITING STYLE:

- Tone: {tone}
- Language level: {language_level}
- Target audience: {target_audience}

Analyze the product image and the following metadata
to create a professional product listing.

PRODUCT INFORMATION:

- Name: {product["name"]}
- Price: ${product["price"]:.2f} (simulated)
- Category: {product["category"]}
- Article type: {product["article_type"]}
- Colour: {product["colour"]}

MANDATORY REQUIREMENTS:

1. Product title:
   Maximum 60 characters.
   Make it attractive and SEO-friendly.

2. Product description:
   Strictly 150-200 words.
   Write three paragraphs of approximately 55-65 words each.
   Describe visible appearance, styling and possible occasions.

3. Key features:
   Exactly 6 separate features.

4. SEO keywords:
   Exactly 12 relevant phrases separated by commas.

ACCURACY RULES:

Use only information supported by the image and metadata.
Do not invent fabric composition, breathability, washing
instructions, available sizes, durability or specifications.
Do not present the simulated price as a verified retail price.
If a detail is uncertain, omit it.

VALIDATION REQUIREMENTS:

Before returning the response, check:
- Title does not exceed 60 characters.
- Description contains 150-200 words.
- Features contain exactly 6 items.
- Keywords contain exactly 12 comma-separated phrases.

OUTPUT FORMAT:

Return only a valid JSON object with four keys:

- title: string
- description: string
- features: array of 6 strings
- keywords: string containing 12 comma-separated phrases
"""

    return prompt


# Test the prompt
if __name__ == "__main__":

    with open(".cache/products/products.json", "r") as file:
        products = json.load(file)

    sample = products[0]

    test_prompt = create_product_listing_prompt(sample)

    print(test_prompt)