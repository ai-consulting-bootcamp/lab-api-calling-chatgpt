# Lab proof – API Calling to ChatGPT (M1.05)

## 1. Goal and artifact
Goal: generate e-commerce product listings automatically from a product image + metadata using OpenAI's vision API.
Artifact: [`product_listing_generator.ipynb`](./product_listing_generator.ipynb). Outputs are in [`outputs/`](./outputs/).

## 2. One run and its evidence
- Input: product 15970, "Turtle Check Men Navy Blue Shirt" (image + name, placeholder price $34.99, category, colour/gender/usage/season).
- Command: `call_vision_api()` with model `gpt-4o-mini`, image sent as base64.
- Evidence: [`outputs/listing_15970.json`](./outputs/listing_15970.json). JSON parsed with title, description, 7 features, keywords. 8,757 tokens in / 284 out.
- The model used visual details not in the metadata (check pattern, short sleeves), so it did read the image.

## 3. Final output
- Batch of 16 products: 15 ok, 1 failed (deliberate test).
- All results: [`outputs/all_listings.json`](./outputs/all_listings.json)
- Failures: [`outputs/failures.json`](./outputs/failures.json)
- Platform-ready table: [`outputs/listings_export.csv`](./outputs/listings_export.csv)

## 4. Failure / limitation
- **Hallucination:** the model invented facts not in the input ("premium cotton", "machine washable"). In real e-commerce this is a risk. Fix: tell the prompt to only state materials/care if given.
- The description was ~125 words, below the 150–200 requested.
- The dataset has no price column, so prices are placeholders by category.
- The lab had no code template for Steps 5–6. I built them from the official OpenAI Python README (Vision, Nested params and Handling errors sections).
- The lab's "Access Github Lab" link pointed to openai/openai-python instead of this repo
- **Placeholder price leaked into titles:** some generated titles include the fake price (e.g. product 15970: "...Navy Blue Shirt for Men - $34.99"). Real prices are needed before publishing, or the prompt should say not to put the price in the title.
- **Outputs change between runs:** the same product got a different title in Step 5 ("Stylish Turtle Check...") and Step 6 ("Chic Turtle Check..."). The model is not deterministic, so listings should be reviewed before publishing.

## 5. Reusable rule for my next lab
Prove one request works before writing the loop, and test error handling on purpose with a broken input.
## 6. Bonus challenges
- **Challenge 3 – Cost tracking:** ~$0.0015 per listing (~$1.48 per 1,000). The image is ~89% of the cost; `detail: "low"` cut cost by ~57% with no visible quality loss on these small images.
- **Challenge 4 – Quality scoring:** automatic checks based on the Step 4 prompt rules. All 15 v1 listings failed (avg 68/100); a targeted v2 prompt raised the average to 85 and removed high-risk claims ("cotton", "machine washable"). Keyword checks produced false positives ("denim" on jeans) and false negatives ("breathability").
- **Challenge 2 – Style customization:** 3 styles × 3 products. Style changes were measurable (sentence length, exclamations), but style instructions sometimes overrode quality rules (Gen Z under 150 words) and leaked into the copy ("Ideal for Gen Z shoppers").
- **Challenge 1 – Multi-image:** not done. The dataset has only one image per product.
- **Challenge 5 – Integration:** partly done (CSV export with product IDs in `outputs/listings_export.csv`).