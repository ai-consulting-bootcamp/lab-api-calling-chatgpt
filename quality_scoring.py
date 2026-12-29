import json
from pathlib import Path

from validate_listing import validate_listing


def score_listing(listing):

    checks = validate_listing(listing)

    score = sum(checks.values()) * 25

    failed_checks = [
        criterion
        for criterion, passed in checks.items()
        if not passed
    ]

    return {
        "score": score,
        "title_characters": len(listing["title"]),
        "description_words": len(
            listing["description"].split()
        ),
        "feature_count": len(listing["features"]),
        "keyword_count": len(
            listing["keywords"].split(",")
        ),
        "failed_checks": failed_checks,
        "needs_review": score < 100
    }


if __name__ == "__main__":

    with open("outputs/style_comparison.json", "r") as file:
        results = json.load(file)

    reports = []

    for result in results:

        assessment = score_listing(result["listing"])

        report = {
            "product_id": result["product_id"],
            "tone": result["tone"],
            "assessment": assessment
        }

        reports.append(report)

        print("\nSTYLE:", result["tone"].upper())
        print("Quality score:", assessment["score"], "/ 100")
        print("Title characters:", assessment["title_characters"])
        print("Description words:", assessment["description_words"])
        print("Features:", assessment["feature_count"])
        print("SEO keywords:", assessment["keyword_count"])
        print("Failed checks:", assessment["failed_checks"])
        print("Needs review:", assessment["needs_review"])


    output_dir = Path("outputs")
    output_dir.mkdir(exist_ok=True)

    with open(output_dir / "quality_report.json", "w") as file:
        json.dump(reports, file, indent=4)

    print("\nQUALITY ASSESSMENT COMPLETE")