# Lab Proof — Automated E-Commerce Product Listing Generator (ChatGPT Vision API)

> **Supporting Artifacts in This Folder:**
> * Notebook: [`API Calling to Chat CPT.ipynb`](./API%20Calling%20to%20Chat%20CPT.ipynb)
> * Metadata & Images: [`products_metadata.json`](./products_metadata.json) | [`product_images/`](./product_images/)
> * Outputs & Logs: [`single_product_listing.json`](./single_product_listing.json) | [`generated_listings.json`](./generated_listings.json) | [`generated_listings.csv`](./generated_listings.csv) | [`failed_listings.json`](./failed_listings.json)

---

## 1. Lab Goal & Artifact Changed

* **Lab Goal:** Build an automated, fault-tolerant e-commerce product listing generator using OpenAI's ChatGPT Vision API (`gpt-4o-mini`) that combines product images (encoded as base64 Data URLs) with structured product metadata (`name`, `price`, `category`, `color`) to generate SEO-ready titles, descriptions, feature bullets, and keywords in strict JSON format.
* **Artifacts Created / Changed:**
  * [`API Calling to Chat CPT.ipynb`](./API%20Calling%20to%20Chat%20CPT.ipynb) — Implemented the end-to-end 6-step workflow: secure environment authentication via `.env`, HuggingFace dataset ingestion (`ashraq/fashion-product-images-small`), local `.jpg` export, base64 Data URL encoding, JSON-enforced multimodal prompting, single-item inference, and batch processing with exponential backoff and error logging.
  * [`.env`](./.env) & [`.gitignore`](./.gitignore) — Configured secure local `OPENAI_API_KEY` storage and excluded `.env` from version control.
  * Output Artifacts — Generated [`single_product_listing.json`](./single_product_listing.json), [`generated_listings.json`](./generated_listings.json), [`generated_listings.csv`](./generated_listings.csv), and [`failed_listings.json`](./failed_listings.json).

---

## 2. One Input / Run & Evidence Produced

### Input Query & Payload (Single-Product Run — Product #0)
* **Metadata Input:**
  * `product_id`: `15970`
  * `name`: `"Turtle Check Men Navy Blue Shirt"`
  * `price`: `103.12`
  * `category`: `"Apparel - Shirts"`
  * `color`: `"Navy Blue"`
* **Image Input:** [`product_images/product_15970.jpg`](./product_images/product_15970.jpg) converted via `build_image_data_url()` into `data:image/jpeg;base64,...` and sent with `"detail": "high"` and `response_format={"type": "json_object"}`.

### Evidence Produced
1. **Authentication & Encoding Checkpoints:**
   * `load_dotenv()` verified `OPENAI_API_KEY` loaded cleanly without hardcoding credentials.
   * Round-trip base64 decode confirmed exact byte-size equality between the original JPEG file and the decoded payload before API transmission.
2. **API Execution & Schema Validation:**
   * `client.chat.completions.create(model="gpt-4o-mini", ...)` succeeded and returned valid raw JSON containing all four required keys (`title`, `description`, `features`, `keywords`), persisted to [`single_product_listing.json`](./single_product_listing.json).
3. **Batch Execution & Fault-Isolation Evidence:**
   * Running `process_products_batch(products_df, num_products=5)` plus 1 intentionally broken test record (`ID 99999`) produced **5/5 valid listings** in [`generated_listings.json`](./generated_listings.json) / [`generated_listings.csv`](./generated_listings.csv) and isolated the missing-file exception into [`failed_listings.json`](./failed_listings.json) without interrupting the batch loop.

---

## 3. Final Output

### Single-Item Output (`single_product_listing.json`)

```json
{
  "product_id": 15970,
  "original_name": "Turtle Check Men Navy Blue Shirt",
  "price": 103.12,
  "category": "Apparel - Shirts",
  "image_path": "product_images/product_15970.jpg",
  "model_used": "gpt-4o-mini",
  "listing": {
    "title": "Turtle Men's Navy Blue Classic Check Casual Shirt",
    "description": "Elevate your everyday wardrobe with the Turtle Check Men Navy Blue Shirt, crafted for effortless style and all-day comfort. Featuring a refined navy blue base accented by a timeless grid check pattern in subtle white and muted blue tones, this button-down shirt transitions seamlessly from smart-casual office days to weekend outings. The tailored silhouette offers a clean, structured drape, complemented by a classic spread collar, full-length front button placket, and buttoned barrel cuffs. A neatly aligned chest pocket adds practical utility without disrupting the crisp symmetry of the check pattern. Pair it with chinos or dark denim for a polished, versatile look built for modern menswear.",
    "features": [
      "Classic navy blue base with a clean, symmetrical grid check pattern",
      "Full front button-down closure with contrasting dark buttons",
      "Structured spread collar suitable for casual or smart-casual styling",
      "Long sleeves finished with adjustable buttoned barrel cuffs",
      "Single functional patch pocket on the left chest",
      "Tailored regular fit designed for comfortable, breathable all-day wear"
    ],
    "keywords": "men navy blue shirt, Turtle check shirt, casual button down shirt, men checkered shirt, long sleeve navy shirt, smart casual menswear, cotton check shirt, office casual shirt"
  }
}Batch Summary Output
5/5 valid catalog SKUs (15970, 39386, 59263, 21379, 53759) converted into e-commerce-ready JSON and CSV rows.

1/1 simulated corrupted record (99999) caught and logged to failed_listings.json.

4. Failure, Limitation, or Unanswered Question
Failure Hit & Resolved:

Missing price Column in Source Dataset: ashraq/fashion-product-images-small lacks a price field required by the prompt template (${price:.2f}). Fixed by injecting seeded synthetic prices (random.seed(42)) during dataset preparation.

Unhandled Missing Image Crash (FileNotFoundError): Passing a broken path (product_images/non_existent_file.jpg) during batch execution would crash the loop. Resolved by adding pre-flight Path.exists() / file-size validation in encode_image_to_base64() and try/except isolation in process_products_batch().

Model & Pipeline Limitations:

Unseen Attribute Hallucination Risk: The vision model accurately describes visual attributes (color, check pattern, collar/cuffs) but cannot verify non-visible specs (e.g., exact fabric blend or washing instructions) unless supplied in metadata.

Sequential Latency at Scale: Synchronous one-by-one API calls work for small batches, but scaling to thousands of products requires AsyncOpenAI concurrency or OpenAI's Batch API to avoid rate-limit bottlenecks and cut token costs.

5. Reusable Rule for Next Lab
Reusable Rule: Always separate transient errors (rate limits, timeouts) from permanent input errors (missing files, invalid schemas)—retry transient API failures with exponential backoff, fail fast on bad inputs into a structured error log (failed_*.json), and enforce response_format={"type": "json_object"} with explicit schema key validation whenever an LLM output feeds downstream code.