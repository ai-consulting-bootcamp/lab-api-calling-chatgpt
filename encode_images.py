import base64
import json


def encode_image_to_base64(image_path):
    """Convert an image into a Base64 string."""

    with open(image_path, "rb") as image_file:
        encoded = base64.b64encode(
            image_file.read()
        ).decode("utf-8")

    return encoded


if __name__ == "__main__":

    with open(".cache/products/products.json", "r") as file:
        products = json.load(file)

    sample = products[0]

    encoded_image = encode_image_to_base64(
        sample["image_path"]
    )

    print("Product:", sample["name"])
    print("Encoded image length:", len(encoded_image))
    print("Encoded prefix:", encoded_image[:40])
    print("Image encoding successful!")