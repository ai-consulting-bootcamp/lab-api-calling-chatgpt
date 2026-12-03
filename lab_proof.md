# Lab Proof — API Calling to ChatGPT

## Overview

This document records one complete run of the product-listing workflow implemented in [`app.ipynb`](./app.ipynb).

The workflow:

1. Loads product metadata and images.
2. Encodes a product image as Base64.
3. Builds a product-listing prompt from dataframe metadata.
4. Sends the prompt and image to the OpenAI vision model.
5. Parses and validates the JSON response.
6. Processes three products and saves the results to `product_listings.json`.

## Step 1 — API setup

The notebook loads the API key from `.env` using `OPENAI_API_KEY` and initializes the OpenAI client:

```python
load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
```

Evidence: the client initialization cell ran without an exception. The `.env` file is excluded by `.gitignore`.

## Step 2 — Dataset preparation

The notebook loaded the Fashion Product Images dataset.

Observed output:

```text
✓ Loaded 100 products
Dataset columns: ['id', 'gender', 'masterCategory', 'subCategory', 'articleType',
                  'baseColour', 'season', 'year', 'usage',
                  'productDisplayName', 'image']
✓ Dataset prepared!
  Total products: 100
```

## Step 3 — Image encoding

The first product image was converted to a Base64 JPEG string.

Observed output:

```text
Encoded image length: 2388 characters
Encoded prefix: /9j/4AAQSkZJRgABAQAAAQABAAD/2wBDAAgGBgcG...
```

This confirms that the image was successfully encoded for an image API request.

## Step 4 — Prompt creation

The prompt was built using product data from the dataframe.

Input used in the test run:

```text
Name: Maxima Men White Dial Analog Chronograph Watch
Price: $38.83
Category: Watches
Additional Info: Color: White, Gender: Men
```

The prompt instructed the model to produce:

- a product title;
- a 150–200 word description;
- 5–7 key features;
- 10–15 SEO keywords;
- valid JSON with `title`, `description`, `features`, and `keywords`.

## Step 5 — Vision API request and JSON parsing

The notebook sent the prompt and the matching product image to the vision model. The response was parsed with `json.loads` and validated against the required fields.

Representative output:

```json
{
  "title": "Maxima Men's White Dial Chronograph Watch",
  "description": "Elevate your style with the Maxima Men White Dial Analog Chronograph Watch...",
  "features": [
    "Sophisticated white dial",
    "Analog chronograph functionality",
    "Durable construction",
    "Stylish and practical design",
    "Perfect for all occasions",
    "Affordable luxury"
  ],
  "keywords": "Maxima watch, men's chronograph watch, white dial watch, analog chronograph, stylish men's watch, durable wristwatch, luxury affordable men's watch, elegant timepiece, men's fashion accessory, versatile men's watch"
}
```

The response was a JSON object rather than free-form Markdown text.

## Step 6 — Batch processing

The notebook selected three products for the batch:

```text
Products to process: 3
```

Final batch output:

```text
Successful results: 3
Errors: 0
Turtle Check Men Navy Blue Shirt
Peter England Men Party Blue Jeans
Titan Women Silver Watch
```

## Saved output

The notebook saved the results to `product_listings.json`:

```text
Results saved to product_listings.json
Total de produtos: 3
```

Each saved result contains product metadata and a structured listing with:

```text
title
description
features
keywords
```

The three generated products were:

1. Turtle Check Men Navy Blue Shirt
2. Peter England Men Party Blue Jeans
3. Titan Women Silver Watch

## Error handling and limitation

Each batch request is wrapped in `try/except`. API, parsing, and validation errors are added to the `errors` list so that one failed product does not stop the remaining products.

## Final result

The complete workflow ran successfully for three products, generated structured JSON listings, and saved them to `product_listings.json`.
