# Lab Proof: API Calling to ChatGPT

## 1. Lab goal and file changed
Goal: build an automated product listing generator. It sends a product image and basic product data to the OpenAI API and gets back a title, a description, key features and SEO keywords.
Files: `apicalling_chatgpt.ipynb`, `product_images/` (the saved product images).

## 2. One run and its evidence
Run: Step 2 code cells in `apicalling_chatgpt.ipynb`. I loaded the first 20 rows of `ashraq/fashion-product-images-small` with `load_dataset(..., split="train[:20]")`. I tested the loop with 3 products first. Then I saved the 20 images to `product_images/` as `product_0.jpg` to `product_19.jpg` and built `products_df` with the columns `id`, `name`, `price`, `category` and `image_path`.

Result: the dataset loaded with the columns `id`, `gender`, `masterCategory`, `subCategory`, `articleType`, `baseColour`, `season`, `year`, `usage`, `productDisplayName` and `image`. `products_df` has 20 rows and 5 columns, and `Path(products_df.iloc[0]["image_path"]).exists()` prints `True`. `name` comes from `productDisplayName` and `category` comes from `subCategory`. The dataset has no price column, so I generated random prices between 9.99 and 99.99 with `random.seed(42)`, so the prices are the same on every run. The 20 products are mixed (shirts, jeans, watches, bags, shoes, slippers, a belt, socks and a bra), which is useful for testing the model on different product types.

![Step 2 output: products_df with 20 rows and the image check](proof_images/step2_products_df.png)

## 3. Final output


## 4. One failure or limitation
Problem: when I ran the loading cell first in a new kernel, it printed `name 'load_dataset' is not defined`, and then `name 'pd' is not defined`. The cause was that the import cell had not been run in this kernel session. The lab template catches this error in `except` and switches to fake local data (`images/product1.jpg`), so the message looked like a download problem. It was not one. I ran the import cell first and the dataset loaded.

Limitation: the dataset has no price column, so the prices in `products_df` are not real. The listing prompt in Step 4 uses the price, so the prices in the generated listings will be random numbers.

## 5. One reusable rule for my next lab
If a notebook says `name 'x' is not defined`, run the import cell first, or restart the kernel and run all cells from the top.
