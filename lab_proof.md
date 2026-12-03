# Lab Proof – API Calling to ChatGPT

## 1. Lab goal
Create an automated workflow that generates e-commerce product listings using product images, metadata and the OpenAI API.

Main file: `product_listings.ipynb`

## 2. Input and evidence
I loaded 20 products from a Hugging Face fashion dataset and successfully processed three products:

- Turtle Check Men Navy Blue Shirt
- Peter England Men Party Blue Jeans
- Titan Women Silver Watch

The API returned JSON responses, which I converted into Python dictionaries.

## 3. Final output
I created a Pandas DataFrame and exported the three product listings to `product_listings.csv`.

Each listing contains a title, description, features and keywords.

## 4. Failure or limitation
AI-generated descriptions can contain unsupported product claims, even when the prompt explicitly asks the model not to invent details.

I also added error handling so that a failed request does not stop the entire process. No errors occurred during the final run.

I tested error handling by requesting a product outside the dataset. The error was successfully caught without crashing the program.

## 5. Reusable rule
Always test one API request successfully before automating multiple requests. Keep API keys in a separate `.env` file and never commit them to GitHub.