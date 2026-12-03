
# Lab Proof - API Calling to ChatGPT

**Author:** Ha Son Phuong

## 1. Lab Goal and Artifact

The goal of this lab was to understand how to integrate
an AI API into an e-commerce automation workflow.

I created a system that takes product images and metadata
and uses GPT-4o to generate product listings automatically.

Each listing contains a product title, description,
key features and SEO keywords.

### Project Files

- [Jupyter Notebook](./day_4.ipynb)
- [Sample Product Listing](./sample_listing.json)
- [Generated Product Listings](./generated_listings.json)
- [Failed Products](./failed_products.json)
- [Product Images](./product_images/)

## 2. Input and Evidence

I loaded the fashion product dataset from Hugging Face:

`ashraq/fashion-product-images-small`

I selected the first 100 products and saved their images
as JPG files.

For my first API request, I used the following product:

- Product ID: 15970
- Name: Turtle Check Men Navy Blue Shirt
- Category: Apparel
- Colour: Navy Blue
- Usage: Casual
- Gender: Men

![Product input](./screenshot_1.png)

I converted the product image into Base64 format and
created a prompt containing the product information.

The encoded image contained 2,388 characters.

I sent the image and prompt to GPT-4o using
`client.responses.create()`.

The API returned a JSON response containing all four
requested elements.

![Successful API response](./screenshot_2.png)

I converted the JSON response into a Python dictionary
using `json.loads()` and saved it as `sample_listing.json`.

## 3. Final Output

I created a reusable function called
`generate_product_listing()` and used a for loop to
process multiple products automatically.

The three products were:

1. Turtle Check Men Navy Blue Shirt
2. Peter England Men Party Blue Jeans
3. Titan Women Silver Watch

### Batch Processing Results

| Metric | Result |
|---|---:|
| Products processed | 3 |
| Successful listings | 3 |
| Failed products | 0 |
| Success rate | 100% |
| Batch execution time | 12 seconds |

![Batch processing results](./screenshot_3.png)

The final listings were saved in
[generated_listings.json](./generated_listings.json).

Any unsuccessful products are recorded separately in
[failed_products.json](./failed_products.json).

### Business Value

From an e-commerce perspective, this automation can reduce
the manual effort required to create product descriptions.

It can also help maintain a consistent listing structure
across a large product catalogue.

However, the generated content should be reviewed before
being published to an online shop.

## 4. Failure and Limitations

### Error Handling

I intentionally provided an image path that did not exist
to test how the system handles missing files.

The program caught the FileNotFoundError using try and
except instead of stopping with an unhandled error.

![Error handling test](./screenshot_4.png)

### Dataset Limitation

The Hugging Face dataset does not contain pricing
information or local image paths.

I confirmed with the Ironhack teaching team that pricing
was only included as an option for the alternative
local-image dataset.

I removed the price requirement from the prompt and
created the image_path column after saving the images.

### Content Quality Limitation

Although the API generated valid JSON, the content was
not always fully accurate or compliant with the prompt.

For example, the generated description mentioned
breathable fabric and easy-care material without
supporting product information.

The first description was also shorter than the
requested 150-200 words.

This shows that a successful API response does not
automatically guarantee high-quality content.

### Security

I stored the API key in a .env file and excluded it
from Git using .gitignore.

I also limited batch processing to three products
to avoid unnecessary API costs.

## 5. Reusable Rule

In future AI automation projects, I will first test
one input and verify the output before processing
multiple inputs.

I will check both the technical result and the quality
of the generated content.

A successful API request does not necessarily mean
that the generated information is correct.

For production use, AI-generated product listings
should be validated before publication.
