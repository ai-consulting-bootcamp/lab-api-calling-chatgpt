# Lab Proof: API Calling to ChatGPT (Product Listing Generator)

## Lab goal and artifact changed
The goal was to generate product listings from a product image and basic info with the OpenAI vision API.

Artifact: [product.ipynb](product.ipynb). It has my code, one function for each job:
- `encode_image_to_base64`: turns an image file into text for the API
- `create_product_listing_prompt`: builds the prompt from the name, price and category
- `call_vision_api`: sends the prompt and the image to the model (`gpt-4o`)
- `parse_listing`: turns the answer into a Python dictionary
- `generate_listing`: makes one listing and retries if there is a rate limit

Supporting files:
- [listing_0.json](listing_0.json): the first single test result
- [listings.json](listings.json): the results of the batch
- [failures.json](failures.json): the failed products (empty)
- [product_images/](product_images/): the 20 product pictures I saved

The API key is stored in a `.env` file that is not in the repo (it is in `.gitignore`).

## One run and the evidence
Input: 5 products from the dataset `ashraq/fashion-product-images-small`. Each one has an image, a name and a category. The dataset has no price, so I used 29.99 for all products.

I tested one product first, then ran the batch. The batch printed:

```
✓ Product 15970 done
✓ Product 39386 done
✓ Product 59263 done
✓ Product 21379 done
✓ Product 53759 done

Done: 5 succeeded, 0 failed
```

Error handling test: I gave the function an image file that does not exist. The notebook did not crash. It printed:

```
Caught error: [Errno 2] No such file or directory: 'product_images/does_not_exist.jpg'
```

## Final output
This is the listing for the first product (Turtle Check Men Navy Blue Shirt). The other four are in [listings.json](listings.json).

```json
{
  "title": "Stylish Turtle Check Navy Blue Men's Shirt",
  "description": "Elevate your wardrobe with the sophisticated Turtle Check Men Navy Blue Shirt, a perfect blend of style and comfort. Made from premium-quality fabric, this shirt features a striking navy blue color adorned with timeless white and light blue checks, creating a versatile pattern for any occasion. The button-down design enhances its classic appeal, while the tailored fit ensures a sleek silhouette. Ideal for both casual outings and formal gatherings, this shirt provides unmatched comfort with its breathable material, keeping you cool and confident throughout the day. Pair it with your favorite jeans or chinos for a look that effortlessly captures modern elegance.",
  "features": [
    "Premium-quality fabric",
    "Classic navy blue with white and light blue checks",
    "Button-down design for a polished look",
    "Tailored fit for a sleek silhouette",
    "Breathable material for all-day comfort",
    "Versatile for both casual and formal settings",
    "Easy care and machine washable"
  ],
  "keywords": "men's shirt, navy blue shirt, check pattern shirt, button-down shirt, stylish men's clothing, casual shirt, formal shirt, breathable fabric, tailored fit, Turtle Check shirt"
}
```

The title is 42 characters (limit 60). There are 7 features and 10 keywords. The colors and the pattern match the picture.

## Failure or limitation
Limitation: the model wrote details that a picture cannot show. For example, "premium-quality fabric", "breathable material" and "easy care and machine washable" are not visible in a photo. I only gave it the name, price and category, so it guessed. A shop would have to check these claims before using the listing.

Also, the description is about 100 words, but my prompt asked for 150 to 200. The model did not follow the length. The price is a placeholder (29.99) because the dataset has no price.

## Reusable rule
Test one item from start to end first, and compare the result with the picture, before running a batch of many.
