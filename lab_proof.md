
### STEPS & LEARNING

Preparing the Dataset:
Loaded the dataset from HIggingFace directly with Python. Loaded the first 100 rows.
Showed first product example: Product: Turtle Check Men Navy Blue Shirt

Encoding Images for API:
Convert product images to base64 format for API transmission.
Hugging Face stores each image as a dictionary containing raw bytes.

Creating the Product Listing Prompt:
Design an effective prompt for generating product listings. This was straight forward just reviewed the proposed prompt, and found it good.

Calling the ChatGPT API with Vision:
Send image and text to ChatGPT API and receive a JSON response with the generated product listing.
Run into an error because the dataset doesn't have a price field: so I updleted the price references in the product info and prompt creation
Tested with gpt-4o and then switch to gpt-6-luna. Luna gave better copy for the description.
