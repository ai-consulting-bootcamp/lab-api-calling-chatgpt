import json


def validate_listing(listing):

    checks = {
        "Title length": (
            0 < len(listing["title"]) <= 60
        ),
        "Description length": (
            150 <= len(listing["description"].split()) <= 200
        ),
        "Number of features": (
            5 <= len(listing["features"]) <= 7
        ),
        "Number of SEO keywords": (
            10 <= len(listing["keywords"].split(",")) <= 15
        )
    }

    return checks


if __name__ == "__main__":

    with open("outputs/first_listing.json", "r") as file:
        result = json.load(file)

    checks = validate_listing(result["listing"])

    print("PRODUCT LISTING VALIDATION")
    print("=" * 40)

    for criterion, passed in checks.items():
        status = "PASS" if passed else "FAIL"
        print(f"{criterion}: {status}")

    print("\nOverall validation:", all(checks.values()))