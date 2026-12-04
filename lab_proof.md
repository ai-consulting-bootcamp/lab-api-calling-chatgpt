# Lab Proof — API Calling to ChatGPT

**Student:** Soma Deb Das  
**Program:** Ironhack — AI Consulting & Integration  
**Date:** 3 December 2026  
**Lab:** Automated Product Listing Generator

---

## 1. Lab Goal and Artifact

The objective of this lab was to integrate the OpenAI API into an automated e-commerce product listing workflow using product images and structured metadata.

The implementation generates SEO-friendly product titles, descriptions, feature lists and keywords using GPT-4o and multimodal inputs.

### Main Artifacts

- [product_listing_generator.ipynb](product_listing_generator.ipynb) — Main implementation, experiments, validation, analysis and learning reflections.
- [app.py](app.py) — Interactive Streamlit e-commerce catalog application.
- [requirements.txt](requirements.txt) — Python dependencies.
- [PROJECT_README.md](PROJECT_README.md) — Project documentation and execution instructions.
- [outputs/](outputs/) — Generated listings, experimental results and integration exports.
- [screenshots/](screenshots/) — Execution evidence, observed failures and corrective actions.

---

## 2. Input, Execution and Evidence

### 2.1 Dataset Preparation

The Hugging Face dataset `ashraq/fashion-product-images-small` was used as the product data source.

Twenty product records were prepared for experimentation. Images were converted to RGB JPEG format, saved locally and encoded using Base64.

Product prices were simulated because verified retail prices were not available in the source dataset.

Supporting artifact: [Prepared product metadata](data/product_metadata.csv).

### 2.2 Single-Image API Execution

The initial experiment used the following product:

| Input | Value |
|---|---|
| Product ID | 15970 |
| Product name | Turtle Check Men Navy Blue Shirt |
| Category | Apparel |
| Simulated price | USD 29.99 |
| Model | GPT-4o |
| Image inputs | 1 |

The API returned a structured product listing containing the required title, description, features and SEO keywords.

| Metric | Recorded Result |
|---|---:|
| Title characters | 42 |
| Description words | 132 |
| Features | 7 |
| SEO keywords | 15 |
| Input tokens | 644 |
| Output tokens | 264 |
| Total tokens | 908 |
| Automated content compliance | 75% |

The API request succeeded, but the generated description did not meet the minimum requirement of 150 words.

Supporting artifact: [Single-image product listing](outputs/sample_product_listing.json).

### 2.3 Batch Processing

The workflow was extended to process multiple products using reusable functions for prompt construction, API communication and content validation.

Five unique products were successfully incorporated into the final e-commerce catalog, exceeding the mandatory requirement of generating listings for at least three products.

Supporting artifacts:

- [Batch-generated listings](outputs/batch_product_listings.json)
- [Batch validation summary](outputs/batch_summary.csv)
- [Batch failure records](outputs/batch_failures.json)
- [Batch quality visualization](outputs/batch_quality_analysis.png)

### 2.4 Error-Handling Verification

Six controlled tests were executed.

| Test Scenario | Result |
|---|---|
| Valid image acceptance | Passed |
| Missing image detection | Passed |
| Corrupted image detection | Passed |
| Temporary API failure recovery | Passed |
| Persistent API failure termination | Passed |
| Insufficient description length detection | Passed |

**Test result: 6/6 passed (100%).**

Temporary API failure testing confirmed recovery after three attempts.

Persistent API failure testing confirmed termination after one initial attempt and two retries.

Mock testing enabled verification without consuming additional API credits.

The description-length test was revised to use a fixed, deliberately non-compliant input, improving reproducibility independently of newly generated API responses.

Supporting artifact: [Error-handling test results](outputs/error_handling_tests.csv).

---

## 3. Final Output

### 3.1 Core Implementation

All seven mandatory implementation steps were addressed:

- [x] OpenAI API setup and authentication.
- [x] Dataset preparation.
- [x] Base64 image encoding.
- [x] Product listing prompt construction.
- [x] Multimodal API integration.
- [x] Batch product processing.
- [x] Error handling and best practices.

Additional requirements:

- [x] Generate listings for at least three products.
- [x] Test error-handling scenarios.
- [x] Review and improve the implementation.
- [x] Complete learning reflections.

### 3.2 Bonus Challenge 1 — Multi-Image Analysis

The multimodal API request was extended to accept multiple images.

| Metric | Single Image | Multiple Images |
|---|---:|---:|
| Images | 1 | 3 |
| Description words | 132 | 103 |
| Features | 7 | 7 |
| SEO keywords | 15 | 15 |
| Total tokens | 908 | 1388 |
| Content compliance | 75% | 75% |
| Estimated cost (USD) | 0.004250 | 0.005225 |

Multiple-image processing increased total token consumption by 52.86% and estimated cost by 22.94%, without improving content compliance.

The additional images were cropped views of the original photograph rather than independent viewing angles. Therefore, the genuine multi-angle requirement was not fully satisfied.

Supporting artifacts:

- [Multi-image comparison](outputs/multi_image_comparison.csv)
- [Multi-image input visualization](outputs/multi_image_input.png)
- [Comparison chart](outputs/multi_image_comparison.png)
- [Multi-image listing](outputs/multi_image_listing.json)

### 3.3 Bonus Challenge 2 — Style Customization

Four marketing configurations were implemented:

| Variant | Tone | Language | Audience |
|---|---|---|---|
| A_formal | Formal | Simple | General adult consumers |
| B_casual | Casual | Simple | General adult consumers |
| C_technical | Formal | Technical | General adult consumers |
| D_young_adults | Casual | Simple | Young adult fashion shoppers |

The generated variations were compared using deterministic content requirements, token consumption and processing time.

The experiment represents an offline style comparison rather than a live commercial A/B test.

Supporting artifacts:

- [Generated style variations](outputs/style_variations.json)
- [Style comparison metrics](outputs/style_comparison.csv)
- [Style comparison visualization](outputs/style_comparison.png)

### 3.4 Bonus Challenge 3 — Cost Tracking and Optimization

| Metric | Recorded Result |
|---|---:|
| Recorded listing generation requests | 11 |
| Input tokens | 7723 |
| Output tokens | 2588 |
| Total tokens | 10311 |
| Estimated total API cost (USD) | 0.045187 |
| Average standard listing cost (USD) | 0.004026 |

#### Prompt Optimization

| Metric | Original | Optimized |
|---|---:|---:|
| Prompt characters | 1378 | 639 |
| Input tokens | 644 | 484 |
| Output tokens | 264 | 218 |
| Total tokens | 908 | 702 |
| Estimated cost (USD) | 0.004250 | 0.003390 |
| Content compliance | 75% | 75% |

The optimized prompt reduced estimated API expenditure by 20.24% while maintaining the same automated content compliance score.

The original compliance deficiency was not resolved.

#### Estimated Large-Scale Costs

| Products | Estimated Cost (USD) |
|---:|---:|
| 100 | 0.4026 |
| 1000 | 4.026 |
| 10000 | 40.26 |
| 100000 | 402.60 |

These estimates use recorded token consumption and standard GPT-4o pricing rather than verified account billing.

Supporting artifacts:

- [Request-level usage and costs](outputs/api_usage_and_costs.csv)
- [Cost by stage](outputs/api_cost_by_stage.csv)
- [Batch cost projections](outputs/api_batch_cost_projection.csv)
- [Prompt optimization comparison](outputs/prompt_optimization_comparison.csv)
- [Optimized product listing](outputs/optimized_product_listing.json)

### 3.5 Bonus Challenge 4 — Quality Scoring

This optional challenge was intentionally skipped.

Basic deterministic content validation and compliance scoring were already implemented in the mandatory workflow.

Enhanced scoring and automatic regeneration remain future improvement opportunities.

### 3.6 Bonus Challenge 5 — E-commerce Integration

The generated listings were consolidated into an e-commerce catalog with unique product identifiers, SKUs and marketing listing identifiers.

| Metric | Recorded Result |
|---|---:|
| Unique products | 5 |
| Total listing variations | 9 |
| Catalog integration checks | 7/7 |
| Shopify CSV validation checks | 8/8 |
| JSON validation checks | 8/8 |
| Total integration checks | 23/23 |
| Local data validation compliance | 100% |

A standalone Streamlit application was developed to support:

- Product and image exploration.
- Marketing style selection.
- Product ID and SKU inspection.
- Generated content preview.
- Automated content validation.
- CSV and JSON downloads.

The application reuses previously generated listings without making additional API requests.

Launch command:

```bash
python -m streamlit run app.py --server.address 127.0.0.1
```

Local application URL: http://127.0.0.1:8501

Supporting artifacts:

- [Streamlit application](app.py)
- [Shopify CSV export](outputs/shopify_product_import.csv)
- [E-commerce JSON catalog](outputs/ecommerce_product_catalog.json)
- [Export validation summary](outputs/ecommerce_export_summary.csv)

---

## 4. Failures, Limitations and Corrective Actions

### 4.1 Failure — Generated Description Below Required Length

**Observed:** The original API-generated description contained 132 words instead of the required minimum of 150 words.

**Impact:** The API request succeeded, but only three of four content requirements were satisfied.

**Corrective action:** Deterministic business requirement validation was implemented to detect and record non-compliant listings.

**Outcome:** The deficiency was successfully detected and retained as experimental evidence. Automatic regeneration was outside the selected implementation scope.

**Learning:** Successful API execution does not guarantee successful fulfillment of business requirements.

### 4.2 Failure — Product-to-Listing Synchronization

**Observed:** Selecting Peter England jeans in the Streamlit application displayed a corresponding jeans image and metadata but incorrect marketing content associated with Manchester United track pants.

**Impact:** Incorrect product information could potentially be displayed to customers.

**Root cause hypothesis:** The original selection mechanism appeared to retain incompatible listing widget state when switching between products.

**Corrective action:**

- Introduced product selection using unique product IDs.
- Created product-specific listing lookup dictionaries.
- Introduced listing selection using unique listing IDs.
- Assigned product-specific Streamlit widget keys.
- Added explicit product-to-listing identifier validation.

**Outcome:** Subsequent browser testing confirmed that the observed product-listing mismatch was resolved.

Before-and-after screenshots provide supporting evidence in the [screenshots directory](screenshots/).

**Learning:** Structural data validation must be complemented by functional application testing.

### 4.3 Multi-Image Limitation

Additional image inputs were generated as cropped views because the prepared dataset contained one image per product.

The experiment demonstrated multi-image API integration but did not establish the benefits of genuine independent viewing angles.

### 4.4 Commercial and Experimental Limitations

- Prices are simulated.
- Product claims require factual review.
- Automated compliance scores do not establish factual accuracy.
- Style comparisons do not establish customer preferences or conversion rates.
- Cost estimates exclude unrecorded API attempts and account-specific pricing.
- Actual manual time savings were not measured.
- Shopify exports were validated locally, not imported into a live store.
- The web application previews existing listings rather than generating new listings interactively.

---

## 5. Reusable Rule for the Next Lab

**Validate inputs before processing, validate outputs against business requirements after processing, and test the complete application workflow before declaring implementation success.**

A successful API response is not sufficient evidence of a reliable AI application.

Additional reusable practices include:

- Prove one request before scaling to batch processing.
- Separate input preparation, API communication and output processing.
- Keep API credentials outside source code.
- Record token usage and operational costs.
- Use controlled tests for predictable software behavior.
- Preserve genuine failures and document corrective actions.
- Avoid unnecessary duplication and blocking manual inputs.

---

## Technical Review and Submission Readiness

The implementation underwent static notebook inspection, controlled error-handling tests, dependency checks and functional application testing.

Verified findings included:

- No duplicate function definitions detected.
- No blocking `input()` calls detected.
- No Python syntax errors detected by static notebook inspection.
- No stored notebook execution errors detected during static review.
- Six successful error-handling tests.
- Twenty-three successful e-commerce integration checks.
- Successful Streamlit application compilation.
- No broken installed package requirements.
- API credentials excluded from Git tracking.

Full fresh notebook execution has not been independently verified. Fresh API requests may produce different results and incur additional charges.

## Supporting Evidence

### Core Implementation

- [Main notebook](./product_listing_generator.ipynb)
- [Sample product listing](./outputs/sample_product_listing.json)
- [Batch-generated listings](./outputs/batch_product_listings.json)
- [Batch summary](./outputs/batch_summary.csv)
- [Error-handling tests](./outputs/error_handling_tests.csv)

### Experimental Analysis

- [Multi-image comparison](./outputs/multi_image_comparison.csv)
- [Multi-image visualization](./outputs/multi_image_comparison.png)
- [Style comparison](./outputs/style_comparison.csv)
- [Style variations](./outputs/style_variations.json)
- [API usage and costs](./outputs/api_usage_and_costs.csv)
- [Cost by stage](./outputs/api_cost_by_stage.csv)
- [Batch cost projections](./outputs/api_batch_cost_projection.csv)
- [Prompt optimization](./outputs/prompt_optimization_comparison.csv)

### E-commerce Integration

- [Streamlit application](./app.py)
- [Shopify CSV export](./outputs/shopify_product_import.csv)
- [E-commerce JSON catalog](./outputs/ecommerce_product_catalog.json)
- [Export validation summary](./outputs/ecommerce_export_summary.csv)

### Additional Evidence

- [Screenshots](./screenshots/)
- [Generated outputs](./outputs/)
- [Prepared metadata](./data/)

## Final Reflection

This lab demonstrated the transition from a single multimodal API request to a structured AI-enabled business workflow.

The most important learning was that reliable AI integration requires more than generating content. It requires secure authentication, input preparation, prompt engineering, deterministic validation, controlled error handling, cost management and end-to-end functional testing.

## Reviewer Feedback — Mandatory Corrections

The two required reviewer corrections were addressed
by refining the product description prompt and
validating the regenerated listings.

| Requirement | Original | Corrected | Status |
|---|---:|---:|---|
| Step 5: Single-image description | 132 words | 173 words | Passed |
| Bonus 1: Multi-image description | 103 words | 170 words | Passed |

Both corrected descriptions satisfy the mandatory
150–200-word requirement and pass all four structural
validation criteria.

The original results were preserved for traceability.

### Correction Evidence

- [Corrected single-image listing](outputs/sample_product_listing.json)
- [Corrected multi-image listing](outputs/multi_image_listing.json)
- [Single-image validation](outputs/reviewer_corrections/single_image_validation.csv)
- [Multi-image validation](outputs/reviewer_corrections/multi_image_validation.csv)
- [Original results and refined prompts](outputs/reviewer_corrections/)
- [Supporting screenshots](screenshots/)

### Impact on Existing Artifacts

The affected batch listing, quality summary,
e-commerce catalogue, Shopify export and API cost
records were synchronized.

The average batch validation score increased from
75% to 80%.

Two additional API requests consumed 2,644 tokens,
with an estimated additional cost of $0.011163.

The cumulative recorded API usage is:

- Requests: 13
- Input tokens: 9,760
- Output tokens: 3,195
- Total tokens: 12,955
- Estimated cost: $0.056350

Historical experimental comparisons were retained.
Other product listings and optional bonus challenge
implementations remain unchanged.

Structural validation does not independently establish
the factual accuracy of generated product claims.
Human review remains necessary before publication.

Both mandatory reviewer corrections have been
completed and locally validated.