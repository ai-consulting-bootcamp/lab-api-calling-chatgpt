# Lab proof

## Goal and files
I built the product listing flow in [Lab_3.ipynb](Lab_3.ipynb). It uses three local images and their details from the [Fashion Product Images dataset](https://huggingface.co/datasets/ashraq/fashion-product-images-small). Dependencies are listed in [requirements.txt](requirements.txt).

## One run
Input: product 15970, "Turtle Check Men Navy Blue Shirt," sample price $29.99, category Shirts, image `product_images/15970.jpg`. The prompt asks for a JSON listing with a 150-200 word description, features, and search terms.

## Evidence and output
I ran all notebook cells. [listings.json](listings.json) contains three listings; their descriptions are 151, 153, and 154 words. The first title is "Turtle Check Men Navy Blue Casual Shirt - Stylish Choice." [failures.json](failures.json) records the missing-image check; the other products still finished.

## Limitation
The dataset has no prices, so the three prices in [products.json](products.json) are sample values. The source images are small, so details beyond the visible color and pattern should be checked before publishing.

## Reusable rule
Run one image through the API before starting a batch, and keep the key in `.env` rather than the notebook.
