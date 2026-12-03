# Lab Proof – ChatGPT API with Vision: Automated Product Listings

**Author:** Seema Homkar

## 1. Lab goal and artifacts

**Goal:** Build an automated product listing generator. It sends a product image and basic metadata (name, price, category) to the OpenAI vision API and gets back a structured listing (title, description, features, SEO keywords) as JSON.

**Files I created or changed:**
- [product_listing_generator.ipynb](product_listing_generator.ipynb): the full workflow (setup, dataset, encoding, prompt, API call, batch, error tests)
- [listings.json](listings.json): generated listings
- [failures.json](failures.json): products that failed, with error type and message
- [.gitignore](.gitignore): excludes `.env` so the API key is never committed
- `product_images/`: the 10 product images used

**Security:** the API key is stored only in `.env`, which is listed in `.gitignore` and was never committed. The notebook only checks that the key exists and never prints it.

## 2. Input / run and evidence

**Setup:** the API key and model name are loaded from `.env` with `python-dotenv`. The model used was `gpt-4o`.

**Dataset:** `ashraq/fashion-product-images-small` from Hugging Face. 100 products loaded, first 10 used. Columns:
`id, gender, masterCategory, subCategory, articleType, baseColour, season, year, usage, productDisplayName, image`.
The dataset has no price column, so I generated random prices (`random.seed(42)`).

**Single-request test (input):** product `15970` – `Turtle Check Men Navy Blue Shirt`, price `90.33`, category `Apparel / Shirts`, image `product_images/product_1.jpg`, encoded to base64.

**Evidence (raw response from the single request):**
```
RAW RESPONSE:
 {
    "title": "Stylish Turtle Check Navy Blue Men's Shirt",
    "description": "Elevate your wardrobe with our Turtle Check Men Navy Blue Shirt, a perfect blend of style and comfort. Crafted from high-quality fabric, this shirt features an eye-catching navy blue check pattern that adds a modern twist to a classic design. Its tailored fit ensures a polished appearance, making it ideal for any occasion, from casual outings to formal events. The shirt is designed with a classic collar and button-down front, offering versatility and elegance. Breathable and lightweight, it's perfect for all-day w (output truncated to the first 600 characters)

Title: Stylish Turtle Check Navy Blue Men's Shirt
Features: ['Navy blue check pattern', 'High-quality, breathable fabric', 'Classic collar with button-down front', 'Tailored fit for a polished look', 'Versatile design for various occasions', 'Lightweight and comfortable', 'Easy to pair with jeans or trousers']
Tokens used: 600
```

**Evidence (parsed result):**
```
Title: Stylish Turtle Check Navy Blue Men's Shirt
Features: Navy blue check pattern, High-quality, breathable fabric
Tokens used: 600
```

**Batch run:** the same pipeline over all 10 products.
```
Done: 10 succeeded, 0 failed
Total tokens: 5941
```

## 3. Final output

**Result:** 10 of 10 products succeeded and 0 failed. Total tokens used: `5941`. Listings are saved in [listings.json](listings.json) and failures in [failures.json](failures.json). failures.json is an empty list ([]) because no product failed.

**Example listing (product `15970`):**
- **Title:** Stylish Turtle Check Navy Blue Men's Shirt
- **Description:** Elevate your wardrobe with our Turtle Check Men Navy Blue Shirt, a perfect blend of style and comfort.
- **Features:** 'Navy blue check pattern', 'High-quality, breathable fabric', 'Classic collar with button-down front'
- **Keywords:** men's shirt, navy blue shirt, check shirt, men's fashion, casual shirt, semi-formal shirt, stylish men's apparel, premium men's shirt, turtle check shirt, versatile men's clothing, tailored fit shirt

**Error handling tests (run on purpose):**
```
Test 1 OK, caught: FileNotFoundError
Test 2 OK, caught: JSONDecodeError
Test 3: {'title': 'Test'}
Test 4 OK, caught: AuthenticationError
```

| Test | What I did | Result |
|---|---|---|
| 1 | Encoded an image file that does not exist | `FileNotFoundError` caught |
| 2 | Parsed text that is not JSON | `JSONDecodeError` caught |
| 3 | Parsed JSON wrapped in a markdown code fence | Fence stripped, JSON parsed correctly |
| 4 | Called the API with a fake key | `AuthenticationError` caught, no retry |

**Error handling design:**
- Temporary errors (rate limit, connection, timeout, server 5xx) are retried with exponential backoff (2s, 4s, 8s).
- Permanent errors (wrong key, bad request) are not retried.
- In the batch loop, a failed product is recorded in `failures.json` and the loop continues with the next product.

## 4. Failure / limitation

- **Typos and case sensitivity:** my first cell failed with a `SyntaxError` because I wrote `load dotenv()` instead of `load_dotenv()`, and then an `ImportError` because I wrote `OPENAI` instead of `OpenAI`. Python names are case-sensitive and spelling-sensitive.
- **Missing packages:** `dotenv` and `pydantic` showed as unresolved until I installed `python-dotenv` in the Day1 kernel and restarted it. The package is named `python-dotenv` but imported as `dotenv`.
- **Made-up prices:** the dataset has no price column, so the prices in the listings are random and not real data.
- **Small batch:** I processed only 10 products, so I cannot say how the rate limits and costs would behave on thousands of products.

## 5. One reusable rule for my next lab

Never put a secret in code: add `.env` to `.gitignore` before creating it, check with `git status` that it is not tracked, and prove one API call works before running a loop.