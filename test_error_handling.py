import json
from unittest.mock import Mock
from openai import OpenAIError

from generate_listing import generate_product_listing


with open(".cache/products/products.json", "r") as file:
    products = json.load(file)

sample = products[0]


# Test 1: Missing image
print("TEST 1: Missing image")

invalid_product = sample.copy()
invalid_product["image_path"] = "missing_image.jpg"

client = Mock()

try:
    generate_product_listing(client, invalid_product)
    print("FAIL: Expected an error")

except FileNotFoundError:
    print("PASS: Missing image error handled")


# Test 2: Invalid JSON response
print("\nTEST 2: Invalid JSON")

client = Mock()

response = client.chat.completions.create.return_value

choice = Mock()
choice.finish_reason = "stop"
choice.message.content = "Invalid JSON response"

response.choices = [choice]

try:
    generate_product_listing(client, sample)
    print("FAIL: Expected an error")

except json.JSONDecodeError:
    print("PASS: Invalid JSON error handled")


# Test 3: Simulated API failure
print("\nTEST 3: API failure")

client = Mock()

client.chat.completions.create.side_effect = OpenAIError(
    "Simulated API error"
)

try:
    generate_product_listing(client, sample)
    print("FAIL: Expected an error")

except OpenAIError:
    print("PASS: API error handled")


print("\nERROR HANDLING TESTS COMPLETE")