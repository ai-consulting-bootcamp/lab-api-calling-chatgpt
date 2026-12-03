# Ironhack Lab — Automated Product Listing Generator

## 1. Lab goal and artifact

**Goal:** Build an automated product listing generator using the OpenAI API and vision capabilities.

**Main artifact:** `script.py`

The Python script loads product data from the Hugging Face fashion product dataset, encodes product images, creates product-specific prompts and sends images and prompts to the OpenAI API.

The generated product listings are returned as JSON and saved as individual files.

## 2. Input, run and evidence

**Input dataset:** `ashraq/fashion-product-images-small`

**Products processed:** First three products from the dataset.

**API model:** GPT-4o

**Execution:** Python script run in VS Code.

**Evidence from the successful run:**

- Three products selected.
- One existing listing skipped to avoid an unnecessary API request.
- Two additional listings generated successfully.
- Three product listing JSON files available.
- Zero failed products.

The script also successfully encoded product images and generated product-specific prompts containing available product metadata.

## 3. Final output

The following files were generated and saved in the Day 4 project folder:

- `product_listing_15970.json`
- `product_listing_39386.json`
- `product_listing_59263.json`
- `product_listing_errors.json`

The generated listings contain:

- SEO-friendly product titles.
- Product descriptions.
- Key product features.
- SEO keywords.

The first listing was generated during the initial API test. The next two were generated during batch processing.

## 4. Failure, limitation and error handling

A controlled error-handling test was performed using a simulated product with a missing image (`None`).

The script raised the expected error:

`'NoneType' object has no attribute 'save'`

The exception was caught successfully, and the script continued running.

**Limitation:** The selected Hugging Face dataset does not contain product prices. Therefore, prices were omitted from the prompts rather than invented.

The script also includes individual product error handling and an error log saved as `product_listing_errors.json`.

## 5. Reusable rule

Test one product successfully before processing multiple products.

Keep image encoding, prompt creation, API requests and output processing separate. Store API credentials securely in environment variables, never directly in the source code.

This makes the workflow easier to test, troubleshoot and reuse.
