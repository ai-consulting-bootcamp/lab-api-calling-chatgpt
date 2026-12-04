# AI-Powered Product Listing Generator

**Ironhack — AI Consulting & Integration**

## Project Overview

This project demonstrates the integration of a multimodal AI API
into an automated e-commerce product listing workflow.

Using GPT-4o, product images and structured metadata are transformed
into SEO-friendly titles, descriptions, feature lists and keywords.

The workflow includes data preparation, API integration, batch
processing, content validation, cost estimation, e-commerce
exports and an interactive Streamlit application.

## Business Objective

Reduce repetitive manual product listing creation while supporting
consistent content requirements, operational scalability and cost
transparency.

## Implementation

- Secure OpenAI API authentication using environment variables.
- Hugging Face fashion product dataset preparation.
- Image conversion and Base64 encoding.
- Dynamic prompt engineering.
- Multimodal API integration with GPT-4o.
- Pydantic Structured Outputs.
- Automated batch processing.
- Deterministic content validation.
- Exception handling, timeouts and exponential backoff.
- Controlled error-handling tests using mock objects.
- Multi-image processing and comparative analysis.
- Marketing style customization.
- API cost tracking and prompt optimization.
- Shopify-oriented CSV and JSON exports.
- Interactive Streamlit web application.

## Key Results

| Metric | Recorded Result |
|---|---:|
| Products prepared | 20 |
| Unique products with standard listings | 5 |
| Customized marketing variations | 4 |
| E-commerce catalog listings | 9 |
| Error-handling tests passed | 6/6 |
| Catalog integration checks passed | 7/7 |
| Shopify CSV validation checks passed | 8/8 |
| JSON validation checks passed | 8/8 |
| Total e-commerce integration checks | 23/23 |
| Recorded listing generation requests | 11 |
| Total recorded tokens | 10,311 |
| Estimated API expenditure | $0.045187 |
| Prompt optimization cost reduction | 20.24% |
| Streamlit web interface | Implemented |

## Bonus Challenges

| Challenge | Status |
|---|---|
| 1 — Multi-image analysis | Implemented with cropped-view limitation |
| 2 — Style customization | Implemented |
| 3 — Cost tracking | Implemented |
| 4 — Quality scoring and automatic regeneration | Intentionally skipped |
| 5 — E-commerce integration | Implemented |

## Project Structure

| File or Directory | Purpose |
|---|---|
| README.md | Official Ironhack repository documentation |
| PROJECT_README.md | Completed project documentation |
| instructions.md | Official lab instructions |
| rubric.md | Official grading criteria |
| lab_proof.md | Primary reviewer entry point |
| product_listing_generator.ipynb | Implementation and learning reflections |
| app.py | Streamlit application |
| requirements.txt | Python dependencies |
| data/ | Prepared product metadata |
| product_images/ | Local product images |
| outputs/ | Listings, validation results and analytical outputs |
| screenshots/ | Execution evidence and functional testing |
| .gitignore | Credential and temporary file exclusions |

## Environment Setup

Python version: 3.11.18

Create and activate a Python environment:

```bash
conda create -n product-listing-env python=3.11.18
conda activate product-listing-env
```

Install the required dependencies:

```bash
python -m pip install -r requirements.txt
```

## API Configuration

Create a local `.env` file containing your authorized API key.

```text
OPENAI_API_KEY=your_api_key_here
```

Never commit the `.env` file or actual API credentials.

## Notebook Execution

Open `product_listing_generator.ipynb` in VS Code or Jupyter.

Select the configured Python environment and execute the notebook
sequentially.

Fresh execution requires internet access, valid API credentials and
access to GPT-4o.

Repeating API generation requests may incur additional charges and
produce different results.

Recorded outputs are included for inspection without additional
API requests.

Full fresh execution in an independently configured environment
has not been verified.

## Streamlit Application

Launch the application from the project directory:

```bash
python -m streamlit run app.py --server.address 127.0.0.1
```

Open http://127.0.0.1:8501 in your browser.

The application supports:

- Product selection and image preview.
- Product ID and SKU inspection.
- Marketing listing style selection.
- Generated content preview.
- Automated content compliance checks.
- Shopify CSV and e-commerce JSON downloads.

The application uses existing saved catalog files and does not
require additional API requests.

Stop the server using Control + C.

## Supporting Artifacts

- [Lab proof](./lab_proof.md)
- [Main notebook](./product_listing_generator.ipynb)
- [Streamlit application](./app.py)
- [Python dependencies](./requirements.txt)
- [Prepared metadata](./data/product_metadata.csv)
- [Sample listing](./outputs/sample_product_listing.json)
- [Batch listings](./outputs/batch_product_listings.json)
- [Batch validation](./outputs/batch_summary.csv)
- [Error-handling tests](./outputs/error_handling_tests.csv)
- [Multi-image comparison](./outputs/multi_image_comparison.csv)
- [Style comparison](./outputs/style_comparison.csv)
- [API usage and costs](./outputs/api_usage_and_costs.csv)
- [Cost projections](./outputs/api_batch_cost_projection.csv)
- [Prompt optimization](./outputs/prompt_optimization_comparison.csv)
- [Shopify CSV export](./outputs/shopify_product_import.csv)
- [E-commerce catalog](./outputs/ecommerce_product_catalog.json)
- [Integration validation](./outputs/ecommerce_export_summary.csv)

Execution evidence is retained in the screenshots/ directory.

## Experimental Findings

### Multi-Image Analysis

Increasing the number of input images from one to three increased
total token consumption from 908 to 1,388 tokens (52.86%).

Estimated API cost increased by 22.94%, while automated content
compliance remained at 75%.

The additional images were cropped views rather than independent
viewing angles.

### Prompt Optimization

Prompt character count decreased from 1,378 to 639 characters.

Estimated API cost decreased from $0.004250 to $0.003390 per
request, representing a reduction of 20.24%.

Content compliance remained at 75%. The existing description
length deficiency was not resolved.

### Functional Testing

Initial Streamlit testing revealed a mismatch between selected
product metadata and displayed listing content.

The selection mechanism was corrected using unique product and
listing identifiers, product-specific widget keys and an explicit
consistency check.

Subsequent testing confirmed that the observed mismatch was resolved.

## Limitations

- Product prices are simulated.
- Generated product claims require factual review.
- Automated compliance does not establish factual accuracy.
- Multi-image testing used cropped views of a single photograph.
- Style comparisons were conducted offline.
- API costs are estimates rather than verified billing amounts.
- Experimental results are based on limited samples.
- Shopify exports were validated locally, not imported into a live store.
- The Streamlit application previews previously generated listings.
- Actual time savings against manual processes were not measured.
- Full independent notebook execution remains unverified.

## References

- OpenAI API: https://developers.openai.com/api/docs
- Dataset: https://huggingface.co/datasets/ashraq/fashion-product-images-small
- Shopify: https://help.shopify.com/en/manual/products/import-export/using-csv
- Streamlit: https://docs.streamlit.io/

## Learning Outcome

Reliable AI integration requires more than successful API
communication. Input preparation, prompt engineering,
deterministic validation, exception handling, cost management
and functional testing are essential to developing usable
AI-enabled business applications.