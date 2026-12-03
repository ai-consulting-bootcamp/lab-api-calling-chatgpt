# Lab Proof - API Calling to ChatGPT
## Code/Workflow
[API Calling ChatGPT Notebook](api_calling_chatgpt.ipynb)
---

## Goal
Generating a product listing from product images and basic metadata for an e-commerce company

---

## One Run: Input and Evidence
- **Dataset & Local Images:** Loaded the first 100 items (`train[:100]`) from `ashraq/fashion-product-images-small` into `products_df`, saved images as `product_images/product_0.jpg` through `product_99.jpg`, and added `image_path`, `name`, `price`, and `category` columns.
- **Single-Item Vision Test (Step 5):** Encoded `product_images/product_0.jpg` to Base64 (`encode_image_to_base64`), built the prompt via `create_product_listing_prompt`, called `gpt-4o-mini` through `client.responses.create`, and parsed the returned JSON listing.
---

## Final Output
- Processed all 100 products in batch (`10m 6.9s`), saving **99** generated listings to `product_listings.json` and logging **1** error (`ID 18839` – *Peter England Men Formal Black Belt*).

```json
[
  {
    "id": 15970,
    "name": "Turtle Check Men Navy Blue Shirt",
    "category": "Topwear",
    "price": 29.99,
    "listing": {
      "title": "Paste generated title from product_listings.json",
      "description": "Paste generated description from product_listings.json",
      "features": [
        "Paste feature 1 from product_listings.json",
        "Paste feature 2 from product_listings.json"
      ],
      "keywords": "paste, seo, keywords, from, product_listings.json"
    }
  }
]
---


## Failure or Limitations
Received ErrorTest regarding missing module; installed it later with %pip install
![Screenshot](<Step 2 - Error.png>)

During the 100-item batch run, 1 item (ID 18839 – Peter England Men Formal Black Belt) failed json.loads() due to an Illegal trailing comma before end of object in the model response; the exception was caught cleanly in try/except and logged in errors without stopping the batch.
![Screenshot](<Error Analysis.png>)