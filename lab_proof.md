# Lab proof - API Calling to ChatGPT (Product Listing Generator)

**Author:** Anca Irimia · **Course:** Ironhack AI Consultant and Integration

## 1. Goal and artifacts

**Goal:** generate e-commerce product listings (title, 150-200 word description, 5-7 features, 10-15 SEO keywords) from a product image plus basic metadata, using the OpenAI Chat Completions API with image input.

| File | What it is |
|---|---|
| [lab_api_calling_chatgpt.ipynb](lab_api_calling_chatgpt.ipynb) | All code, step by step: client, dataset, image encoding, prompt, API call with retries, JSON parsing, quality check, batch, error tests, evidence |
| [outputs/](outputs/) | Evidence written by the run: raw API responses, single run, listings (JSON + CSV), failures, error tests, summary |
| [product_images/](product_images/) | The 20 product images saved from the dataset |
| `.env` (not committed) | Holds the API key; listed in `.gitignore` |

**Design decisions**

- **Model:** `gpt-4.1-mini` (image input, low cost, accepts `temperature`), set with `OPENAI_MODEL` in `.env`.
- **API key:** read from `.env` with `python-dotenv`; the notebook prints only a masked key (`sk-...XXXX`).
- **Dataset:** first 20 products of `ashraq/fashion-product-images-small` (HuggingFace); images saved as JPEG in `product_images/`.
- **Image transport:** base64 data URL inside the user message, `detail="low"` to keep image tokens low.
- **Output format:** JSON mode (`response_format={"type": "json_object"}`) + a parser that also strips markdown fences + a check that all 4 keys exist.
- **Errors:** images are validated before any API call (missing, empty, unsupported, corrupted). Temporary API errors (429, timeouts, 5xx) are retried with exponential backoff (2/4/8/16 s + jitter). Permanent errors (401, 400, 404) fail at once. In the batch, every failure is recorded and the loop continues.

## 2. How I ran it

1. `pip install openai datasets pandas pillow python-dotenv`
2. Created `.env` with `OPENAI_API_KEY` and `OPENAI_MODEL=gpt-4.1-mini`.
3. Ran the notebook cells in order in VS Code (Python 3.12 kernel): Steps 1-5 (one product), Step 6 (batch of 12: 10 real + 2 broken on purpose), Step 7 (4 error scenarios), Step 8 (prints section 3 below).

## 3. One run: input, evidence, final output

### 3.1 Input (one product)

| Field | Value |
|---|---|
| Product id | 15970 |
| Name | Turtle Check Men Navy Blue Shirt |
| Category | Apparel > Topwear > Shirts |
| Additional info | Colour: Navy Blue; Gender: Men; Season: Fall; Usage: Casual |
| Price | not in dataset |
| Image | product_images/15970.jpg (60 x 80 px) |
| Settings | model `gpt-4.1-mini-2025-04-14`, detail `low`, temperature 0.7 |

### 3.2 Evidence the run produced

- Run at (UTC): 2026-12-03T14:45:51+00:00
- Response id: `chatcmpl-Er2M8cNv7ZdeO2ZsrToNFjeq8gZ0n`, finish reason: `stop`
- Tokens: 286 prompt + 282 completion = 568
- Latency: 4.4 s, attempts: 1
- Files: outputs/single_run.json, outputs/raw/15970.json
- Quality check: description has 113 words (asked 150-200)

### 3.3 Final output

**Title:** Turtle Check Men Navy Blue Casual Shirt for Fall

**Description:** Elevate your casual wardrobe with the Turtle Check Men Navy Blue Shirt, designed for the modern man. Crafted in a classic navy blue shade, this shirt features a timeless check pattern that effortlessly blends style and comfort. Perfect for the fall season, it adds a sophisticated yet relaxed vibe to any outfit. The shirt boasts a button-down front, a neatly structured collar, and long sleeves with buttoned cuffs that allow versatile styling options. Its breathable fabric ensures comfort throughout the day, making it ideal for casual outings or office casual wear. Whether paired with jeans or chinos, this shirt is a must-have staple for those who appreciate hassle-free fashion with a refined edge.

**Key features:**

- Classic navy blue check pattern
- Button-down front with full placket
- Structured collar for a sharp look
- Long sleeves with buttoned cuffs
- Ideal for casual and office wear
- Perfect fall season topwear
- Comfortable, breathable fabric

**SEO keywords:** men's navy blue shirt, check shirt men, casual men's shirt, fall shirts for men, button-down shirt, long sleeve shirt, men's topwear, casual fall shirt, navy check shirt, comfortable men's shirt, men's casual apparel, stylish men's shirt, breathable men's shirt

### 3.4 Batch run

- 10 of 12 succeeded, 2 failed, 5672 tokens, 49.8 s.
- Files: outputs/listings.json, outputs/listings.csv, outputs/failures.json, outputs/run_summary.json

### 3.5 Failures recorded

| Where | Case | Stage | Error | Message |
|---|---|---|---|---|
| batch | product broken_missing | image | ImageError | Image not found: product_images\no_such_file.jpg |
| batch | product broken_corrupt | image | ImageError | Image is corrupted or unreadable: product_images\corrupt_test.jpg (UnidentifiedImageError) |
| error test | missing image file | image | ImageError | Image not found: product_images\does_not_exist.jpg |
| error test | corrupt image file | image | ImageError | Image is corrupted or unreadable: product_images\corrupt_test.jpg (UnidentifiedImageError) |
| error test | unknown model name | api | NotFoundError | Error code: 404 - The model `gpt-model-that-does-not-exist` does not exist or you do not have access to it. |
| error test | invalid API key | api | AuthenticationError | Error code: 401 - Incorrect API key provided: sk-this-***********************0000. You can find your API key at https:// |

## 4. Failures and limitations I hit

- **Quality rules not always followed:** in the single run the model returned a 113-word description although the prompt asked for 150-200 words (an earlier test run gave 101 words). In the batch, `quality_check` flagged all 10 of 10 listings (details in the `quality_warnings` column of [outputs/listings.csv](outputs/listings.csv)). JSON mode guarantees valid JSON, not the requested length. Next step: make the length rule stricter in the prompt, or regenerate flagged listings automatically.
- **Invented detail:** the listing in 3.3 says "breathable fabric" (description and features), and an earlier test run said "Lightweight material ideal for layering", although the prompt says not to invent materials. The image is only 60 x 80 px, so the material is not visible: the model filled the gap with a guess. Generated listings need a human check before publishing.
- **Low-resolution images:** the "small" dataset images are 60 x 80 px, so the model sees colour and pattern, not fabric or small details. Descriptions lean on the metadata.
- **No prices:** the dataset has no price column, so listings have no price. The prompt function already accepts a price for a real catalogue.
- **Handled failures:** section 3.5 lists the broken batch entries (missing and corrupted image, caught before any API call) and the error tests (unknown model, invalid API key, not retried).

## 5. Reusable rule for my next lab

**Prove one request end-to-end and save its raw response before writing the loop. In the loop, record each failure and keep going.**

## 6. Short reflection

- **API integration:** key in the environment → client → request (text + image) → call → parse → validate → save. One function per step, so each step can be tested alone.
- **Error handling:** in a batch of thousands of products, one bad image or one rate limit must not stop the job or lose finished results.
- **Prompt engineering:** naming the exact JSON keys + JSON mode gave valid JSON every time. Length and "do not invent" rules were not always followed, so an automatic quality check is needed.
- **Images in APIs:** the image has to be encoded as base64; image size and `detail` drive token cost (about 520-610 tokens per listing in this run).
- **Security and cost:** key only in `.env` (git-ignored), masked when printed; `detail="low"`, 1 s delay between calls, token usage logged for every request.
- **Automation:** one listing took about 4-5 seconds (12 products in 49.8 s, including 1 s pauses), compared with roughly 10-15 minutes when written by hand.