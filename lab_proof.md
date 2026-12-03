# Lab Proof — API Calling to ChatGPT (Lab M1.05)

**Author:** Sajesh Sankaranarayanan
**Date:** 2026-12-03

## 1. Goal and artifacts

**Goal:** Build a generator that sends a product image and its metadata to a vision-capable OpenAI model and gets back a product listing as JSON (title, description, features, SEO keywords). It should work across a batch of products and handle errors without crashing.

**Files in this PR:**

| File | What it is |
|---|---|
| [`product_listing_generator.ipynb`](./product_listing_generator.ipynb) | The notebook: client setup, dataset prep, image encoding, prompt builder, API call, batch loop |
| [`outputs/listings.json`](./outputs/listings.json) | Generated listings for the batch run |
| [`outputs/failures.json`](./outputs/failures.json) | Products that failed, with the error type and message |
| `.gitignore` | Excludes `.env` so the API key is never committed |

**Setup:**
- The API key is loaded from `.env` with `python-dotenv` (`OPENAI_API_KEY`). It is not in the notebook or in git.
- Model: `TODO: model name`
- Dataset: `ashraq/fashion-product-images-small` (Hugging Face), first `TODO: N` products.

**Code structure:** I followed the lab's tip of one function per job.
- `encode_image_to_base64(path)`: reads a saved JPG and returns base64.
- `create_product_listing_prompt(name, price, category, additional_info)`: builds the prompt.
- `generate_listing(product)`: makes the API call. It retries rate-limit errors with backoff and parses the JSON, falling back to the raw text.
- `process_products(df)`: runs the batch loop, saves results and records failures.

## 2. One run: input and evidence

### Step 2: Checkpoint: Verify that you can access product information and images.

```
Loading product dataset...
Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
Generating train split: 100%|██████████| 44072/44072 [00:00<00:00, 91041.49 examples/s]
✓ Loaded 100 products
Dataset columns: ['id', 'gender', 'masterCategory', 'subCategory', 'articleType', 'baseColour', 'season', 'year', 'usage', 'productDisplayName', 'image']

✓ Dataset prepared!
  Total products: 100
```
### Step 3: Checkpoint: Verify that image encoding works correctly.
```
Encoded image length: 2388 characters
'data:image/jpeg;base64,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'
```

### Step 4: Checkpoint: Verify that your prompt includes all necessary information and clear instructions.
```
==================================================
PROMPT TEMPLATE
==================================================
You are an expert e-commerce copywriter. Analyze the product image and create a compelling product listing.

Product Information:
- Name: Wireless Bluetooth Headphones
- Price: $79.99
- Category: Electronics
- Additional Info: Noise cancelling, 30-hour battery

Please create a professional product listing that includes:

1. **Product Title** (catchy, SEO-friendly, 60 characters max)
2. **Product Description** (detailed, 150-200 words)
   - Highlight key features and benefits
   - Use persuasive ...
```
### Step 5: Checkpoint: Verify that:
* API call succeeds
* Response is received
* JSON is parsed correctly
```
Selected 15 products
{
  "id": 15970,
  "name": "Turtle Check Men Navy Blue Shirt",
  "status": "ok",
  "listing": {
    "title": "Stylish Turtle Check Navy Blue Men's Casual Shirt",
    "description": "Elevate your casual wardrobe with the Turtle Check Men Navy Blue Shirt, a perfect blend of style and comfort. This classic navy blue shirt features a sophisticated check pattern that effortlessly adds a touch of elegance to any outfit. Crafted from high-quality, breathable fabric, it ensures you stay comfortable throughout the day. The tailored fit combined with a smart collar design provides a polished look, making it ideal for both weekend outings and casual Fridays at the office. Pair it with your favorite jeans or chinos for a versatile look that never goes out of style.",
    "features": [
      "Premium quality fabric",
      "Classic navy blue check design",
      "Tailored fit for a smart appearance",
      "Comfortable and breathable material",
      "Suitable for various casual occasions",
      "Stylish collar and button-front",
      "Easy to pair with jeans or chinos"
    ],
    "keywords": "men's shirt, navy blue shirt, check pattern shirt, casual shirt, stylish men's shirt, breathable fabric shirt, tailored fit shirt, weekend wear, everyday fashion"
  },
  "tokens": 740
}
```

## 3. Final output (batch run)

```[1/15] 15970 Turtle Check Men Navy Blue Shirt         -> ok
[2/15] 39386 Peter England Men Party Blue Jeans       -> ok
[3/15] 59263 Titan Women Silver Watch                 -> ok
[4/15] 21379 Manchester United Men Solid Black Track  -> ok
[5/15] 53759 Puma Men Grey T-shirt                    -> ok
[6/15] 1855 Inkfruit Mens Chain Reaction T-shirt     -> ok
[7/15] 30805 Fabindia Men Striped Green Shirt         -> ok
[8/15] 26960 Jealous 21 Women Purple Shirt            -> ok
[9/15] 29114 Puma Men Pack of 3 Socks                 -> ok
[10/15] 30039 Skagen Men Black Watch                   -> ok
[11/15] 9204 Puma Men Future Cat Remix SF Black Casua -> ok
[12/15] 48123 Fossil Women Black Huarache Weave Belt   -> ok
[13/15] 18653 Fila Men Cush Flex Black Slippers        -> ok
[14/15] 47957 Murcia Women Blue Handbag                -> ok
[15/15] 46885 Ben 10 Boys Navy Blue Slippers           -> ok

Processed: 15 | Succeeded: 15 | Failed: 0 | Total time: 60.1 s
Reloaded 15 listings from outputs/listings.json```

## 4. Failure or limitation

**The dataset doesn't match the lab template, and its images are tiny.**

- `ashraq/fashion-product-images-small` has **no `price` column and no `image_path` column**. The images are stored as PIL objects in an `image` column.
  - The template's Step 3 (`products_df.iloc[0]["image_path"]`) failed as written. I saved each image to `product_images/<id>.jpg` and added an `image_path` column.
  - The template's Step 4 (`${price:.2f}`) needs a price, so I added **invented prices**. Listings must not be read as real pricing.
- The images are only **about 60 px wide**. The prompt asks the model to describe materials and design details it can't actually see. What I observed: `TODO: e.g. the model described fabric texture it can't see / fell back on the product name`.

**What would fix it:** use the full-size version of the dataset, or real product photos, and tell the model to describe only what it can see.

## 5. Reusable rule for my next lab

**Check the data's real columns before you trust a template.** Print `df.columns` and one row first, because templates are often written for a different dataset than the one they link to.

`TODO (optional): replace this with your own rule if a different lesson stood out`
