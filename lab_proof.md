# Lab Proof — API Calling to ChatGPT (Product Listing Generator)

## 1. Goal and artifact
**Goal:** Generate e-commerce product listings (title, description, features, SEO keywords) from a product image plus metadata, using the OpenAI vision API.

**Artifact:** [`lab_product_listings.ipynb`](lab_product_listings.ipynb). It contains one function per concern: `encode_image`, `build_prompt`, `generate_listing`, `process_batch`.

| File | What it is |
|---|---|
| [`lab_product_listings.ipynb`](lab_product_listings.ipynb) | The code, executed, with outputs |
| [`data/products.json`](data/products.json) + [`data/images/`](data/images/) | 5 products from HuggingFace `ashraq/fashion-product-images-small` |
| [`outputs/single_listing.json`](outputs/single_listing.json) | The first single request (step 5) |
| [`outputs/listings.json`](outputs/listings.json) | Batch output, 5 listings |
| [`outputs/failures.json`](outputs/failures.json) | Batch failure log |
| [`requirements.txt`](requirements.txt) | Dependencies |

**Run it:** put `OPENAI_API_KEY=...` in a `.env` file in this folder or a parent folder (never committed), then run `pip install -r requirements.txt`, then run all cells.

## 2. One run: input and evidence
**Input:** product `15970` with image [`data/images/15970.jpg`](data/images/15970.jpg)
```
Product name: Turtle Check Men Navy Blue Shirt
Category: Apparel > Topwear > Shirts
Target: Men, Casual use
Colour: Navy Blue
Price: EUR 29.99
```
**Request:** `gpt-4o-mini`, Chat Completions, image sent as a base64 data URL (`detail: low`), `response_format=json_object`, `temperature=0.7`.

**Evidence:** HTTP 200, valid JSON, 3015 input tokens and about 190 output tokens. The model's `visual_check` says the image matches the metadata. See [`outputs/single_listing.json`](outputs/single_listing.json).

## 3. Final output
Batch of 6 inputs (5 real products and 1 deliberately broken one): **5 succeeded, 1 failed and was logged**.

| ID | Generated title |
|---|---|
| 15970 | Stylish Turtle Check Men Navy Blue Shirt |
| 39386 | Stylish Peter England Men Party Blue Jeans |
| 59263 | Titan Women Silver Watch … |
| 21379 | Manchester United Men's Solid Black Track Pants |
| 53759 | Puma Men's Grey T-Shirt … |

Cost: about $0.0006 per listing, so about $5.60 for 10,000 listings (gpt-4o-mini list prices).

Error handling that was tested:
- Missing image file: `FileNotFoundError`, recorded in `failures.json`, and the batch continued.
- Invalid API key: `AuthenticationError` (401) was caught.
- Model that does not exist: `NotFoundError` (404) was caught.
- JSON wrapped in ```json fences: the fallback parser strips the fences.
- Rate limit, timeout and connection errors: retries with exponential backoff (1s, 2s, 4s). These are implemented but were not triggered in this run.

## 4. Failure / limitation
- Even if I tried to limit this via prompt (no hallucinations) listings still contain claims that are not in the image, such as "comfortable fit for all-day wear". Maybe the images are too small and the older models hallucinate more?
- **Cost:** about 3000 input tokens per image, even though they are small seems too much.
- **Prices are missing:** I decided with Claude to make up prices

## 5. Reusable rule
  
1. Following the structure of the case, I and Claude started checking step by step, running  small trial cases and then going for the full flow. 
2. "Streaming" the dataset in batches will also help to make it reusable, by this we can use infinitly big data soruces, not loading everything in  memory.  
