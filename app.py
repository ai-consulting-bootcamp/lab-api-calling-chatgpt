import streamlit as st
import json
from pathlib import Path

# --------------------------------------------------
# 1. Application configuration
# --------------------------------------------------

st.set_page_config(
    page_title="AI Product Listing Explorer",
    page_icon="🛍️",
    layout="wide"
)

st.title("AI Product Listing Explorer")

st.caption(
    "Ironhack AI Consulting & Integration | "
    "E-commerce Integration Demonstration"
)

# --------------------------------------------------
# 2. Locate saved catalog files
# --------------------------------------------------

BASE_DIR = Path(__file__).resolve().parent

JSON_PATH = (
    BASE_DIR / "outputs/ecommerce_product_catalog.json"
)

CSV_PATH = (
    BASE_DIR / "outputs/shopify_product_import.csv"
)

# Check required input files
if not JSON_PATH.is_file():

    st.error(
        "Product catalog not found. "
        "Please execute the notebook export steps first."
    )

    st.stop()

# Load existing generated listings
with open(
    JSON_PATH,
    "r",
    encoding="utf-8"
) as file:

    catalog = json.load(file)

products = catalog["products"]

if not products:

    st.warning("No products found in the catalog.")
    st.stop()

# --------------------------------------------------
# 3. Catalog overview
# --------------------------------------------------

col1, col2, col3 = st.columns(3)

col1.metric(
    "Unique Products",
    catalog["summary"]["total_products"]
)

col2.metric(
    "Listing Variations",
    catalog["summary"]["total_listing_variations"]
)

col3.metric(
    "Catalog Status",
    "Draft"
)

st.divider()

# --------------------------------------------------
# 4. Product and style selection
# --------------------------------------------------

st.sidebar.header("Product Selection")

# Create product lookup dictionary
product_lookup = {
    product["product_id"]: product
    for product in products
}

# Select product using its unique identifier
selected_product_id = st.sidebar.selectbox(
    "Choose a product",
    options=list(product_lookup.keys()),
    format_func=lambda product_id: (
        product_lookup[product_id]["original_name"]
    ),
    key="selected_product_id"
)

# Retrieve selected product
selected_product = product_lookup[selected_product_id]

# Create listing lookup for selected product only
variant_lookup = {
    variant["listing_id"]: variant
    for variant in selected_product["listing_variations"]
}

# Select listing using its unique identifier
selected_listing_id = st.sidebar.selectbox(
    "Choose a listing style",
    options=list(variant_lookup.keys()),
    format_func=lambda listing_id: (
        variant_lookup[listing_id]["style"]
    ),
    key=f"listing_selector_{selected_product_id}"
)

# Retrieve selected listing
selected_variant = variant_lookup[selected_listing_id]

# Verify product-listing consistency
if not selected_variant["listing_id"].startswith(
    selected_product_id + "-"
):

    st.error("Product and listing identifiers do not match.")
    st.stop()

# --------------------------------------------------
# 5. Display product information
# --------------------------------------------------

image_col, content_col = st.columns([1, 2])

with image_col:

    image_path = BASE_DIR / selected_product["image_path"]

    if image_path.is_file():

        st.image(
            str(image_path),
            caption=selected_product["original_name"],
            width=200
        )

    else:

        st.warning("Product image unavailable.")

    st.subheader("Product Information")

    st.write("Product ID:", selected_product["product_id"])
    st.write("SKU:", selected_product["sku"])
    st.write("Category:", selected_product["product_type"])

    st.metric(
        "Product Price",
        f"${selected_product['price']:.2f}"
    )

    st.caption(
        f"Price source: {selected_product['price_source']}"
    )

with content_col:

    st.header(selected_variant["title"])

    st.caption(
        f"Listing style: {selected_variant['style']}"
    )

    st.subheader("Product Description")

    st.write(selected_variant["description"])

    st.subheader("Key Features")

    for feature in selected_variant["features"]:

        st.write(f"• {feature}")

    st.subheader("SEO Keywords")

    st.write(selected_variant["seo_keywords"])

# --------------------------------------------------
# 6. Content validation
# --------------------------------------------------

st.divider()

st.subheader("Content Compliance")

validation = selected_variant["validation"]

checks_passed = sum(validation.values())

total_checks = len(validation)

quality_score = checks_passed / total_checks * 100

st.metric(
    "Automated Content Compliance",
    f"{quality_score:.0f}%"
)

st.progress(checks_passed / total_checks)

for check, passed in validation.items():

    if passed:

        st.write(f"✅ {check}")

    else:

        st.write(f"❌ {check}")

if selected_variant["requires_review"]:

    st.warning(
        "This listing does not satisfy all "
        "automated content requirements."
    )

else:

    st.success(
        "All automated content checks passed."
    )

st.caption(
    "Automated compliance does not guarantee factual "
    "accuracy or commercial publication readiness."
)

# --------------------------------------------------
# 7. Export downloads
# --------------------------------------------------

st.divider()

st.subheader("Download Catalog Exports")

download_col1, download_col2 = st.columns(2)

with download_col1:

    if CSV_PATH.is_file():

        st.download_button(
            label="Download Shopify CSV",
            data=CSV_PATH.read_bytes(),
            file_name="shopify_product_import.csv",
            mime="text/csv"
        )

    else:

        st.warning("Shopify CSV not found.")

with download_col2:

    st.download_button(
        label="Download E-commerce JSON",
        data=JSON_PATH.read_bytes(),
        file_name="ecommerce_product_catalog.json",
        mime="application/json"
    )

# --------------------------------------------------
# 8. Application disclaimer
# --------------------------------------------------

st.divider()

st.caption(
    "Local demonstration only. Prices are simulated. "
    "Products are not published to a live Shopify store. "
    "Existing AI-generated listings are reused without "
    "additional API requests."
)