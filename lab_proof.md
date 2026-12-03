# Lab Proof: API Calling to ChatGPT

## 1. Lab goal and file changed
Goal: build an automated product listing generator. It sends a product image and basic product data to the OpenAI API and gets back a title, a description, key features and SEO keywords.
Files: `apicalling_chatgpt.ipynb`, `product_images/` (the saved product images).

## 2. One run and its evidence
Run: Step 2 code cells in `apicalling_chatgpt.ipynb`. I loaded the first 20 rows of `ashraq/fashion-product-images-small` with `load_dataset(..., split="train[:20]")`. I tested the loop with 3 products first. Then I saved the 20 images to `product_images/` as `product_0.jpg` to `product_19.jpg` and built `products_df` with the columns `id`, `name`, `price`, `category` and `image_path`.

Result: the dataset loaded with the columns `id`, `gender`, `masterCategory`, `subCategory`, `articleType`, `baseColour`, `season`, `year`, `usage`, `productDisplayName` and `image`. `products_df` has 20 rows and 5 columns, and `Path(products_df.iloc[0]["image_path"]).exists()` prints `True`. `name` comes from `productDisplayName` and `category` comes from `subCategory`. The dataset has no price column, so I generated random prices between 9.99 and 99.99 with `random.seed(42)`, so the prices are the same on every run. In Step 4 I decided not to use the price in the prompt, so the `price` column is not used after Step 2. The 20 products are mixed (shirts, jeans, watches, bags, shoes, slippers, a belt, socks and a bra), which is useful for testing the model on different product types.

![Step 2 output: products_df with 20 rows and the image check](proof_images/step2_products_df.png)

Run: Step 3 code cell in `apicalling_chatgpt.ipynb`. I defined `encode_image_to_base64(image_path)`. It opens the file in binary mode (`"rb"`), reads the bytes, encodes them with `base64.b64encode` and decodes the result to a normal string. I tested it on one product only: the first row of `products_df`, `product_images/product_0.jpg`.

Result: the encoded text has 2,388 characters and starts with `/9j/4AAQSkZJRgABAQAAAQABAAD/2wBDAAgGBgcG`. `/9j/` is how the first bytes of a JPEG file look in base64, so the file was read correctly. The file itself is 1,789 bytes, so the text is about one third bigger (1,789 x 4/3 is about 2,385, plus padding). The API request is JSON, which is text, so the image must be turned into text before it can be sent. The image is only 60 x 80 pixels.

![Step 3 output: encoded image length and prefix](proof_images/step3_encode.png)

Run: Step 4 code cells in `apicalling_chatgpt.ipynb`. I defined `create_product_listing_prompt(product_name, category, additional_info=None)` from the lab's template, but I removed the `price` parameter and the `Price:` line. The dataset has no price column, my prices from Step 2 are random, and the instructor confirmed that price is only an option for the local-images backup. Then I called the function with the real data of product 0: `products_df.iloc[0]["name"]` and `["category"]`, and printed the whole prompt.

Result: the printed prompt has `Name: Turtle Check Men Navy Blue Shirt` and `Category: Topwear`, and there is no `Price:` line. The `Additional Info` line is empty, so it leaves a blank line. In the code the JSON example uses double braces `{{ }}`, and in the printed prompt they appear as single braces, so the f-string did not treat the JSON as variables. The prompt asks for JSON with the fixed keys `title`, `description`, `features` and `keywords`, so in Step 5 `json.loads` can turn the answer into a dictionary. No API call was made in this step, so it cost nothing.

![Step 4 output: the printed prompt for product 0](proof_images/step4_prompt.png)

## 3. Final output


## 4. One failure or limitation
Problem: when I ran the loading cell first in a new kernel, it printed `name 'load_dataset' is not defined`, and then `name 'pd' is not defined`. The cause was that the import cell had not been run in this kernel session. The lab template catches this error in `except` and switches to fake local data (`images/product1.jpg`), so the message looked like a download problem. It was not one. I ran the import cell first and the dataset loaded.

Limitation: the dataset has no price column, so the prices I generated in Step 2 are not real. I removed the price from the prompt in Step 4, so the generated listings do not contain a price. If a real price list exists, the function would need a `price` parameter again.

Limitation (Step 3): the images are very small, 60 x 80 pixels (1,789 bytes for `product_0.jpg`). The model will see the product type and the main colors, but probably not fine details such as logos or fabric. The listings may be less specific than with larger images.

## 5. One reusable rule for my next lab
If a notebook says `name 'x' is not defined`, run the import cell first, or restart the kernel and run all cells from the top.
