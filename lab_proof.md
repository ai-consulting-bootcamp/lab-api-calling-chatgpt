# Lab Proof: API Calling to ChatGPT

## Goal

Build an automated product-listing workflow that uses product metadata and images from the Hugging Face dataset `ashraq/fashion-product-images-small`.

The workflow loads products, encodes their images, sends the images and prompts to the OpenAI API, parses the generated JSON, and saves the listings.

## Main artifact

- Notebook: [`lab4.ipynb`](./lab4.ipynb)
- Generated listings: [`product_listings.json`](./product_listings.json)
- Error log: [`product_errors.json`](./product_errors.json)

The API key was loaded through an environment variable. The secret key is not included in the notebook or this proof file.

## Workflow completed

1. Loaded the first 100 products from the Hugging Face dataset.
2. Converted the dataset metadata into a pandas DataFrame.
3. Used the dataset's `image` column, which contains PIL images.
4. Converted each image to JPEG bytes and then to Base64.
5. Created a product-listing prompt using the product metadata.
6. Sent the prompt and image to the OpenAI Responses API with `gpt-4o`.
7. Parsed each response as JSON.
8. Saved successful listings and failures to separate JSON files.

## Test run and evidence

The batch test processed 10 products.

- Successful listings: 10
- Failed products: 0
- Output file: [`product_listings.json`](./product_listings.json)
- Error file: [`product_errors.json`](./product_errors.json)

The output contains the following fields for each product:

```json
{
  "id": 15970,
  "product_name": "Turtle Check Men Navy Blue Shirt",
  "listing": {
    "title": "...",
    "description": "...",
    "features": ["..."],
    "keywords": ["..."]
  }
}
```

The notebook checkpoint confirmed that:

- Multiple products were processed.
- Results were saved correctly.
- Errors were collected without stopping the entire batch.
- The generated responses contained valid JSON.

## Failure or limitation

The first dataset attempt failed with `ModuleNotFoundError: No module named 'datasets'` because the installation command was commented out. Installing `datasets[vision]` in the active notebook environment resolved the issue.

One quality limitation is that the model can sometimes infer details such as comfort or fit that are not directly visible in an image. The prompt was therefore updated to instruct the model not to invent unsupported product attributes.

## Reusable rule

Test one product first, validate the response format, and only then process a larger batch. Keep successful results and errors in separate files so individual failures do not interrupt the whole workflow.
