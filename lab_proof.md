# Lab Proof: API Calling to ChatGPT

## 1. Lab goal and file changed
Goal: build an automated product listing generator. It sends a product image and basic product data to the OpenAI API and gets back a title, a description, key features and SEO keywords.
Files: `apicalling_chatgpt.ipynb`, `product_images/` (the saved product images), `listings.json` (the 20 listings from Step 6) and `listings_improved.json` (the 20 listings from the bonus challenge).

## 2. One run and its evidence
Run: Step 1 code cells in `apicalling_chatgpt.ipynb`. I loaded the key from a `.env` file with `load_dotenv(...)`, read it with `os.getenv("OPENAI_API_KEY")` and created the client with `OpenAI(api_key=...)`. The `.env` file is in a folder outside this repo (`Documents/Ironhack/dotenv`), and my `.gitignore` ignores `dotenv/` and `.env` files, so the key is never committed. The notebook only has the path, never the key.

Result: the checkpoint printed `True` (the key is set) and `<class 'openai.OpenAI'>` (the client was created without errors). I print only `True` or `False`, never the key. This step makes no API call, so it cost nothing.

![Step 1 output: key is set and client created](proof_images/step1_setup.png)

Run: Step 2 code cells in `apicalling_chatgpt.ipynb`. I loaded the first 20 rows of `ashraq/fashion-product-images-small` with `load_dataset(..., split="train[:20]")`. I tested the loop with 3 products first. Then I saved the 20 images to `product_images/` as `product_0.jpg` to `product_19.jpg` and built `products_df` with the columns `id`, `name`, `price`, `category` and `image_path`.

Result: the dataset loaded with the columns `id`, `gender`, `masterCategory`, `subCategory`, `articleType`, `baseColour`, `season`, `year`, `usage`, `productDisplayName` and `image`. `products_df` has 20 rows and 5 columns, and `Path(products_df.iloc[0]["image_path"]).exists()` prints `True`. `name` comes from `productDisplayName` and `category` comes from `subCategory`. The dataset has no price column, so I generated random prices between 9.99 and 99.99 with `random.seed(42)`, so the prices are the same on every run. In Step 4 I decided not to use the price in the prompt, so the `price` column is not used after Step 2. The 20 products are mixed (shirts, jeans, watches, bags, shoes, slippers, a belt, socks and a bra), which is useful for testing the model on different product types.

![Step 2 output: products_df with 20 rows and the image check](proof_images/step2_products_df.png)

Run: Step 3 code cell in `apicalling_chatgpt.ipynb`. I defined `encode_image_to_base64(image_path)`. It opens the file in binary mode (`"rb"`), reads the bytes, encodes them with `base64.b64encode` and decodes the result to a normal string. I tested it on one product only: the first row of `products_df`, `product_images/product_0.jpg`.

Result: the encoded text has 2,388 characters and starts with `/9j/4AAQSkZJRgABAQAAAQABAAD/2wBDAAgGBgcG`. `/9j/` is how the first bytes of a JPEG file look in base64, so the file was read correctly. The file itself is 1,789 bytes, so the text is about one third bigger (1,789 x 4/3 is about 2,385, plus padding). The API request is JSON, which is text, so the image must be turned into text before it can be sent. The image is only 60 x 80 pixels.

![Step 3 output: encoded image length and prefix](proof_images/step3_encode.png)

Run: Step 4 code cells in `apicalling_chatgpt.ipynb`. I defined `create_product_listing_prompt(product_name, category, additional_info=None)` from the lab's template, but I removed the `price` parameter and the `Price:` line. The dataset has no price column, my prices from Step 2 are random, and the instructor confirmed that price is only an option for the local-images backup. Then I called the function with the real data of product 0: `products_df.iloc[0]["name"]` and `["category"]`, and printed the whole prompt.

Result: the printed prompt has `Name: Turtle Check Men Navy Blue Shirt` and `Category: Topwear`, and there is no `Price:` line. The `Additional Info` line is empty, so it leaves a blank line. In the code the JSON example uses double braces `{{ }}`, and in the printed prompt they appear as single braces, so the f-string did not treat the JSON as variables. The prompt asks for JSON with the fixed keys `title`, `description`, `features` and `keywords`, so in Step 5 `json.loads` can turn the answer into a dictionary. No API call was made in this step, so it cost nothing.

![Step 4 output: the printed prompt for product 0](proof_images/step4_prompt.png)

Run: Step 5 code cells in `apicalling_chatgpt.ipynb`. I created the client with `load_dotenv` and `OpenAI(api_key=os.getenv("OPENAI_API_KEY"))`. The key is in a `.env` file outside the repo, and I only printed `os.getenv("OPENAI_API_KEY") is not None` to check it. I wrote `generate_listing(row)`, which sends the prompt and the base64 image of one product to `gpt-4o` with `client.responses.create`. I ran it once, for product 0 only, and printed `response.output_text` and `response.usage`. Then I wrote `parse_listing(text)` to turn the answer into a dictionary.

Result (first run, shown in the screenshot): the call worked. Usage: 482 input tokens, 257 output tokens, 739 in total, which is about half a cent at gpt-4o list prices. The model answered with JSON inside a ```json code fence, so `parse_listing` removes the fence and then uses `json.loads`. The parsed listing has the title "Stylish Turtle Check Navy Blue Men's Shirt" (43 characters), 7 features and a description of 97 words. The prompt asked for 150 to 200 words, so the model did not follow the length instruction.

Second run: when I used Restart and Run All, the API was called again and the answer was different. The title became "Stylish Navy Blue Checkered Men's Shirt", the description had 110 words and the usage was 756 tokens (482 in, 274 out). The output saved in the notebook is from this second run. The same prompt and image do not give the same answer twice, and the description was too short in both runs.

![Step 5 output (first run): API answer, token usage and parsed values](proof_images/step5_api_call.png)

Run: Step 6 code cells in `apicalling_chatgpt.ipynb`. I processed the products in two stages: first `products_df.head(3)`, then the other 17 rows with `products_df.iloc[3:]`. The loop calls `generate_listing` and `parse_listing` inside one `try/except`, adds each success to `results` and each failure to `failures` (with the `id`, the error and the raw answer), and adds `response.usage.total_tokens` after each call. I saved the 20 listings in [`listings.json`](listings.json) with `json.dump` and read them back with `json.load`. I also tested the error handling on purpose with a copy of a row whose image path does not exist.

Result: the 3-product stage gave 3 ok, 0 failed and 2,285 tokens. The full batch gave 20 ok, 0 failed and 15,105 tokens in total, about 755 tokens per product and roughly 8 cents at gpt-4o list prices. `len(results) + len(failures)` is 20. The failure test gave `0 ok, 1 failed`, with the error `[Errno 2] No such file or directory: 'product_images/does_not_exist.jpg'` and `raw: None`, so it failed before the API call and cost nothing.

Quality check of the 20 listings against my prompt: 19 of 20 titles have 60 characters or less (one has 61), 20 of 20 have 5 to 7 features, 18 of 20 have 10 to 15 keywords, and 0 of 20 descriptions have 150 to 200 words. The descriptions have between 98 and 131 words, an average of 111.7.

![Step 6 batch: 20 ok, 0 failed, 15,105 tokens](proof_images/step6_batch.png)
![Step 6 failure test: missing image is recorded in the failures list](proof_images/step6_failure_test.png)
![Step 6 quality check: counts against the prompt rules](proof_images/step6_quality.png)

Bonus run: Challenge 4 (quality scoring) in `apicalling_chatgpt.ipynb`. I wrote `check_listing(listing)`, which returns the list of broken rules, and scored each listing as 4 minus the number of problems. I gave `generate_listing` an optional `extra` instruction and wrote `generate_checked(row, max_attempts=2)`, which checks a listing and tries again at most once with a stricter instruction. I tested three wordings on products that had failed, and then ran all 20 products with the best one. The results are in [`listings_improved.json`](listings_improved.json). `listings.json` from Step 6 is unchanged.

Bonus result: on the 20 listings from Step 6, all 20 were flagged and the average score was 2.85 out of 4. The wording "between 150 and 200 words" gave 148 and 137 words, "about 180 words" gave 145 and 145, and "about 220 words" gave 173 and 175, so the model writes about 20% fewer words than I ask for. With the 220-word instruction, the 20 listings had 20 of 20 titles up to 60 characters, 20 of 20 with 5 to 7 features, 18 of 20 descriptions with 150 to 200 words and 20 of 20 with 10 to 15 keywords. The average score was 3.9 out of 4. The descriptions had 144 to 187 words (average 165.4). Two descriptions still failed, with 147 and 144 words. The run used 32,068 tokens for 40 calls, about twice as much as Step 6, because attempt 1 failed for all 20 products. Starting with the stricter instruction would have been cheaper.

![Bonus: improved batch, quality counts and average score](proof_images/bonus_batch.png)

## 3. Final output
The batch generated 20 product listings with `gpt-4o` from 20 product images, with no failures. They are saved in [`listings.json`](listings.json). Each listing has `id`, `name`, `title`, `description`, `features` and `keywords`. The whole batch used 15,105 tokens, about 8 cents. For example, the Turtle Check shirt got the title "Navy Blue Checkered Shirt for Men - Casual Elegance" and the Titan watch got "Elegant Titan Silver Women's Watch - Timeless Style".

Quality against my prompt: 19 of 20 titles up to 60 characters, 20 of 20 with 5 to 7 features, 18 of 20 with 10 to 15 keywords, and 0 of 20 descriptions with 150 to 200 words (98 to 131 words, average 111.7).

## 4. One failure or limitation
Problem: when I ran the loading cell first in a new kernel, it printed `name 'load_dataset' is not defined`, and then `name 'pd' is not defined`. The cause was that the import cell had not been run in this kernel session. The lab template catches this error in `except` and switches to fake local data (`images/product1.jpg`), so the message looked like a download problem. It was not one. I ran the import cell first and the dataset loaded.

Limitation: the dataset has no price column, so the prices I generated in Step 2 are not real. I removed the price from the prompt in Step 4, so the generated listings do not contain a price. If a real price list exists, the function would need a `price` parameter again.

Limitation (Step 5): the model does not always follow the prompt. The description has 97 words, but I asked for 150 to 200. The model also invents details it cannot see in a 60 x 80 pixel image, such as "premium cotton fabric" and "button-down design". A listing like this needs a human check before publishing. The answer also came with a ```json fence, so `json.loads` on the raw text would fail. `parse_listing` only removes a fence that starts with exactly ```json.

Limitation (Step 3): the images are very small, 60 x 80 pixels (1,789 bytes for `product_0.jpg`). The model will see the product type and the main colors, but probably not fine details such as logos or fabric. The listings may be less specific than with larger images.

Limitation (Step 6): the model followed the structure of the prompt (JSON, 5 to 7 features, about 10 to 15 keywords), but not the exact lengths. 0 of 20 descriptions reached 150 words, and one title had 61 characters. If the length matters, the prompt needs a stricter instruction (for example "at least 150 words"), or the code needs to check the length and ask again. I did not test this, to keep the cost low. Another limit: I only tested the error handling with a missing image file. I did not trigger a rate-limit error or an invalid JSON answer, so those cases are untested, and the loop has no retry.

Mistake I made and fixed: my first quality check counted characters for the description and the keywords (`len(...)` on text), which gave `20 of 20` and `0 of 20`. Both numbers were wrong. After I used `.split()` and `.split(",")`, the real counts were 0 of 20 and 18 of 20.

## 5. One reusable rule for my next lab
If a notebook says `name 'x' is not defined`, run the import cell first, or restart the kernel and run all cells from the top.

Run All calls the API again and costs money, and the answer is different each time. Before I use it, I check that the cells with API calls are limited to one or two products, and I keep a screenshot of the run I describe in my notes.
