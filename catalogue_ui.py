import json
from html import escape
from pathlib import Path


with open("outputs/product_catalogue.json", "r") as file:
    products = json.load(file)


cards = []

for product in products:

    image = Path(product["image_path"]).resolve().as_uri()
    title = escape(product["title"])
    description = escape(product["description"])
    category = escape(product["category"])
    sku = escape(product["sku"])

    cards.append(f"""
    <article class="product">
        <img src="{image}" alt="{title}">

        <div class="content">
            <span class="draft">Draft - review required</span>

            <h2>{title}</h2>

            <p class="metadata">
                {category} | SKU: {sku}
            </p>

            <p class="price">
                ${product["price"]:.2f} (simulated)
            </p>

            <p class="score">
                Format score: {product["quality_score"]}/100
            </p>

            <details>
                <summary>Product description</summary>
                <p>{description}</p>
            </details>
        </div>
    </article>
    """)


csv_link = Path(
    "outputs/product_catalogue.csv"
).resolve().as_uri()

json_link = Path(
    "outputs/product_catalogue.json"
).resolve().as_uri()


page = """
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>AI Product Catalogue</title>

<style>
body {
    font-family: Arial, sans-serif;
    background: #f4f6f8;
    color: #092c3d;
    margin: 0;
}

header {
    background: #092c3d;
    color: white;
    padding: 32px;
}

main {
    max-width: 1200px;
    margin: auto;
    padding: 24px;
}

.toolbar {
    display: flex;
    gap: 12px;
    flex-wrap: wrap;
    margin-bottom: 24px;
}

input {
    padding: 12px;
    border: 1px solid #cccccc;
    border-radius: 6px;
    flex: 1;
    min-width: 180px;
}

a {
    background: #087f8c;
    color: white;
    padding: 12px;
    border-radius: 6px;
    text-decoration: none;
}

.catalogue {
    display: grid;
    grid-template-columns: repeat(
        auto-fill, minmax(250px, 1fr)
    );
    gap: 20px;
}

.product {
    background: white;
    border: 1px solid #dddddd;
    border-radius: 12px;
    overflow: hidden;
}

.product[hidden] {
    display: none;
}

.product img {
    width: 100%;
    height: 220px;
    object-fit: contain;
    background: white;
}

.content {
    padding: 20px;
}

h2 {
    font-size: 19px;
}

.draft {
    color: #8a5700;
    background: #fff1d6;
    padding: 6px;
    font-size: 12px;
}

.metadata {
    color: #666666;
    font-size: 13px;
}

.price {
    font-size: 20px;
    font-weight: bold;
}

.score {
    color: #087f8c;
    font-weight: bold;
}

summary {
    cursor: pointer;
}

</style>
</head>

<body>

<header>
    <h1>AI Product Catalogue</h1>
    <p>Ironhack Lab M1.05 - Product Listing Generator</p>
</header>

<main>

<div class="toolbar">

    <input id="search"
           type="search"
           placeholder="Search products..."
           aria-label="Search products">

    <a href="CSV_LINK" download>Export CSV</a>
    <a href="JSON_LINK" download>Export JSON</a>

</div>

<p id="count"></p>

<section class="catalogue">
PRODUCT_CARDS
</section>

</main>

<script>
const search = document.getElementById("search");
const products = document.querySelectorAll(".product");

function filterProducts() {
    const query = search.value.toLowerCase();
    let visible = 0;

    products.forEach(product => {
        const searchableText =
    product.querySelector("h2").textContent + " " +
    product.querySelector(".metadata").textContent;

const match = searchableText
    .toLowerCase().includes(query);
        product.hidden = !match;

        if (match) visible++;
    });

    document.getElementById("count").textContent =
        visible + " products";
}

search.addEventListener("input", filterProducts);
filterProducts();
</script>

</body>
</html>
"""


page = page.replace("PRODUCT_CARDS", "\n".join(cards))
page = page.replace("CSV_LINK", csv_link)
page = page.replace("JSON_LINK", json_link)


output = Path(".cache/catalogue_preview.html")
output.parent.mkdir(exist_ok=True)

output.write_text(page, encoding="utf-8")

print("Catalogue interface created successfully")
print("Products displayed:", len(products))
print("File:", output)