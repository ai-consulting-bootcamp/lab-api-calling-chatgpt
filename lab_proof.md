# Lab proof: API Calling to ChatGPT (product listing generator)

## 1. Goal and artifact
- **Goal:** turn a product photo plus basic details (name, category, colour) into a ready-to-use shop listing with the OpenAI API (vision).
- **Artifacts I made:**
  - [`product_listing_lab.ipynb`](product_listing_lab.ipynb): the notebook with all the code.
  - [`listings.json`](listings.json): the generated listings for 10 products, plus a failures list.
  - `.env`: holds `OPENAI_API_KEY`. It is in `.gitignore`, so it never goes to GitHub.

## 2. Workflow (core path)
1. **Client from env var:** `load_dotenv()` reads the key from `.env`, and `OpenAI(api_key=os.getenv("OPENAI_API_KEY"))` builds the client. Check printed `Key loaded: True`.
2. **Dataset:** `load_dataset("ashraq/fashion-product-images-small", split="train", streaming=True)` from Hugging Face, first 10 products with `ds.take(10)`.
3. **Encode image:** `encode_image()` saves the PIL image as JPEG in memory and turns it into a base64 string. First product = 2,388 characters, starting with `/9j/` (the JPEG signature).
4. **Prompt:** `build_prompt()` is an f-string template with name, category / article type and colour, and asks for JSON with keys `title, description, features, seo_keywords`.
5. **One request:** `client.responses.create(model="gpt-4o-mini", ...)` with `input_text` and `input_image` (data URL), plus `text={"format": {"type": "json_object"}}`. Parsed with `json.loads(response.output_text)`.
6. **Batch:** `generate_listing()` wraps steps 3 to 5. The loop runs over all 10 products with `try/except`, records failures, and waits `time.sleep(1)` between calls. Results are saved to `listings.json`.

## 3. One run: input and evidence
**Input** (product 15970, plus its photo):
```
Name: Turtle Check Men Navy Blue Shirt
Category: Apparel / Shirts
Colour: Navy Blue
```
**Output:**
```json
{
  "title": "Turtle Check Men Navy Blue Shirt",
  "description": "Elevate your casual wardrobe with the Turtle Check Men Navy Blue Shirt. Crafted from high-quality fabric, this shirt combines comfort and style, making it perfect for both casual outings and social gatherings. The elegant navy blue check pattern adds a touch of sophistication to your look, while the breathable material keeps you feeling fresh all day long.",
  "features": [
    "Color: Navy Blue",
    "Stylish check pattern",
    "Made from high-quality breathable fabric",
    "Comfortable fit for all-day wear",
    "Suitable for casual and semi-formal occasions"
  ],
  "seo_keywords": "Navy Blue Shirt, Men's Apparel, Casual Shirt, Check Pattern Shirt, Turtle Check Shirt"
}
```

## 4. Final output
The batch printed `10 ok, 0 failed`. All listings are in [`listings.json`](listings.json):

| ID | Title |
|---|---|
| 15970 | Turtle Check Men Navy Blue Shirt |
| 39386 | Peter England Men Party Blue Jeans |
| 59263 | Titan Women Silver Watch |
| 21379 | Manchester United Men Solid Black Track Pants |
| 53759 | Puma Men Grey T-shirt |
| 1855 | Inkfruit Men's Chain Reaction T-shirt - Grey |
| 30805 | Fabindia Men Striped Green Shirt |
| 26960 | Jealous 21 Women Purple Shirt |
| 29114 | Puma Men Pack of 3 Socks - Navy Blue |
| 30039 | Skagen Men Black Watch |

## 5. Failures and limitations I hit
- **Hallucination:** the shirt listing says "high-quality breathable fabric", but the model can't know the fabric from a photo. JSON mode guarantees the *format*, not the *facts*. A real shop would need a human check or a stricter prompt ("only describe what is visible or given").
- **Setup failures:**
  - `pip install` first went into the Mac's system Python 3.9, not my `Day_1` environment. Fixed with `python -m pip install ...`.
  - Running the encode cell before the dataset cell gave `NameError: name 'first' is not defined`. Cells must run top to bottom.
- **Repo:** I first forked the wrong repo (OpenAI's `openai-python` SDK) from the lab link, then moved my work into the correct fork of `ai-consulting-bootcamp/lab-api-calling-chatgpt`.
- **Titles:** the titles mostly copy the dataset name. Asking for a more catchy title would improve them.

## 6. Reusable rule for my next lab
Prove one request works before building the loop, and always install with `python -m pip` inside the active environment.

## Reflection (short)
- **API integration:** key in `.env`, build the client, prepare the input (base64 image + prompt), call, parse, then handle errors.
- **Error handling:** `try/except` lets the batch keep going and logs which product failed and why.
- **Prompt design:** fixed JSON keys made the output consistent and easy to save.
- **Automation:** 10 listings in under a minute, versus writing each one by hand.
- **Security:** the key never appears in the notebook or on GitHub.
