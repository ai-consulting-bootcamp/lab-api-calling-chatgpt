# Lab M1.05 - API Calling to ChatGPT

## 1. Project Objective

Develop an AI-powered e-commerce product listing generator
using Python, product photographs, metadata and the OpenAI API.

The application generates structured product listings, validates
outputs, handles errors, tracks costs and exports product data.

## 2. Working Environment

- Operating system: macOS
- Hardware: Intel-based MacBook Pro
- IDE: Visual Studio Code
- Conda environment: ai-consulting
- Python: 3.11.13
- AI model: GPT-4o-mini
- Version control: Git and GitHub

Dependencies:
- OpenAI
- python-dotenv
- Pillow
- datasets

Dependency versions are recorded in [requirements.txt](requirements.txt).

The environment, imports and dependency compatibility were checked.
The pip check command reported no broken requirements.

## 3. Dataset Preparation

Dataset: Fashion Product Images Small

Source:
https://huggingface.co/datasets/ashraq/fashion-product-images-small

The dataset contains 44,072 product records.
A subset of 20 products was prepared locally.

Product metadata included:
- Product ID
- Product name
- Category
- Article type
- Colour
- Simulated price
- Image path

The price of $29.99 was simulated for educational purposes.

Implementation: [prepare_dataset.py](prepare_dataset.py)

## 4. Image Encoding

Product images were converted into Base64 strings for
transmission to the OpenAI Vision API.

Implementation: [encode_images.py](encode_images.py)

## 5. Prompt Engineering

A structured prompt was developed with product metadata,
visual analysis instructions, accuracy rules and JSON formatting.

Required output:
- Product title: maximum 60 characters
- Product description: 150-200 words
- Key features: 5-7 items
- SEO keywords: 10-15 comma-separated phrases

Implementation: [create_prompt.py](create_prompt.py)

## 6. OpenAI API Integration

The application sends product photographs and text prompts
to GPT-4o-mini and receives structured JSON responses.

API credentials are loaded from a local .env file.

Implementation: [generate_listing.py](generate_listing.py)

Evidence:
- [Initial listing](outputs/first_listing_v1.json)
- [Improved listing](outputs/first_listing.json)

## 7. Validation

Python automatically checks:
- Title length
- Description word count
- Number of features
- Number of SEO keywords

The improved initial product listing passed all four checks.

Implementation: [validate_listing.py](validate_listing.py)

Validation checks formatting and does not guarantee
factual accuracy.

## 8. Batch Processing

Three additional products were processed:

1. Peter England Men Party Blue Jeans
2. Titan Women Silver Watch
3. Manchester United Men Solid Black Track Pants

Results:
- Products generated: 3
- Validation passed: 3
- Processing errors: 0

Implementation: [batch_processing.py](batch_processing.py)

Evidence:
- [Batch listings](outputs/batch_listings.json)
- [Batch errors](outputs/batch_errors.json)

## 9. Error Handling

Three simulated error scenarios were tested:

- Missing image: PASS
- Invalid JSON response: PASS
- API failure: PASS

The tests use mocked responses and do not require paid API calls.

Implementation: [test_error_handling.py](test_error_handling.py)

## 10. Bonus Challenge 1: Multi-image Analysis

A personally owned Marc Jacobs handbag was photographed
from four different perspectives.

Original image resolution: 4032 x 3024 pixels.
Processed resolution: 1024 x 768 pixels.

The original photographs were preserved.

Experiment:
- Test A: one front-view photograph
- Test B: front, side and back photographs

Both requests used the same model, prompt, metadata
and validation requirements.

| Metric | Single image | Multiple images |
|---|---:|---:|
| Images | 1 | 3 |
| Description words | 109 | 128 |
| Format score | 75/100 | 75/100 |
| Input tokens | 3060 | 8726 |
| Output tokens | 241 | 279 |
| Estimated cost USD | 0.000604 | 0.001476 |

Total estimated experiment cost: $0.002080.

Multiple images provided additional visible product details
but increased token usage and estimated costs.

Both descriptions failed the minimum word-count requirement.

Material composition, authenticity, dimensions and retail
price were not independently verified.

Implementation: [multi_image_analysis.py](multi_image_analysis.py)

Evidence: [Multi-image comparison](outputs/multi_image_comparison.json)

Personal photographs are excluded from GitHub.

## 11. Bonus Challenge 2: Advanced Prompt Customization

Configurable parameters:
- Tone
- Language level
- Target audience

Formal and casual descriptions were generated
for the same product.

This was a controlled style comparison, not a live
customer A/B test.

Implementation: [style_comparison.py](style_comparison.py)

Evidence: [Style comparison](outputs/style_comparison.json)

## 12. Bonus Challenge 3: Cost Tracking

The application records input, output and cached tokens
and calculates estimated API costs.

Style comparison results:
- Total tokens: 6909
- Estimated cost: $0.001297
- Estimated cost for 1000 similar requests: $0.6485

Implementation: [cost_tracking.py](cost_tracking.py)

Evidence: [Cost report](outputs/cost_report.json)

These estimates cover recorded experiments rather than
the complete historical API expenditure.

## 13. Bonus Challenge 4: Quality Scoring and Regeneration

Four validation checks contribute 25 points each
to a maximum format score of 100.

Initial results:
- Formal listing: 75/100, 139 description words
- Casual listing: 75/100, 142 description words

After one corrective regeneration attempt:

| Style | Previous score | New score | Description words |
|---|---:|---:|---:|
| Formal | 75 | 75 | 147 |
| Casual | 75 | 100 | 153 |

The formal listing remained flagged for review.

Estimated regeneration cost: $0.001329.

Implementation:
- [quality_scoring.py](quality_scoring.py)
- [regenerate_listings.py](regenerate_listings.py)

Evidence:
- [Quality report](outputs/quality_report.json)
- [Regeneration report](outputs/regeneration_report.json)

## 14. Bonus Challenge 5: E-commerce Integration Prototype

A local visual product catalogue was developed.

Features:
- Four distinct products
- Product images
- Unique SKUs
- Product search
- Expandable descriptions
- Simulated prices
- Format scores
- Draft status
- Human review indicators
- CSV and JSON exports

Implementation:
- [export_catalogue.py](export_catalogue.py)
- [catalogue_ui.py](catalogue_ui.py)

Evidence:
- [CSV catalogue](outputs/product_catalogue.csv)
- [JSON catalogue](outputs/product_catalogue.json)

The browser interface runs locally.
No live commercial platform integration was performed.

## 15. Troubleshooting

Issues encountered and resolved:

1. Python interpreter mismatch:
   Selected the existing Python 3.11.13 Conda environment.

2. Dependency installation:
   Installed the datasets package and checked compatibility.

3. Incorrect AI-generated description length:
   Improved the prompt and implemented automatic validation.

4. Mock object was not subscriptable:
   Corrected the simulated API response structure.

5. File not found:
   Corrected the trailing dot in the quality scoring filename.

6. Incorrect catalogue search results:
   Restricted search to product titles and metadata.

7. Large personal photographs:
   Resized copies using Pillow while preserving originals.

## 16. Limitations

- Prompt instructions cannot guarantee valid AI output.
- Format validation does not establish factual accuracy.
- Multiple photographs increase token usage and costs.
- The dataset images have limited resolution.
- Prices are simulated.
- API cost calculations are estimates.
- Experimental results are based on a small sample.
- Product descriptions require human verification.
- No live e-commerce platform was connected.

## 17. Reproducible Workflow

1. Activate the ai-consulting environment.
2. Install the recorded dependencies if necessary.
3. Configure the local OpenAI API key.
4. Prepare the dataset.
5. Encode the images.
6. Generate product listings.
7. Validate the output.
8. Execute batch processing.
9. Test error handling.
10. Compare styles and track costs.
11. Score and regenerate failed listings.
12. Compare single-image and multi-image analysis.
13. Export the catalogue.
14. Generate the local catalogue interface.

Personal photographs must be supplied locally for the
multi-image experiment.

Live API generation commands consume API credits.

## 18. Lessons Learned

AI integration requires more than sending a prompt
and accepting the generated response.

Reliable workflows require validated inputs,
structured outputs, deterministic validation,
error handling, cost monitoring and human oversight.

Reusable rule:
Always verify the working environment, validate AI outputs
and protect sensitive information before deployment.

## 19. Final Result

Four distinct dataset products passed format validation
and were exported into a local e-commerce catalogue.

All five bonus challenges were implemented or explored,
with the e-commerce integration demonstrated as a local
prototype.

Failed experimental validation results were preserved
as evidence rather than concealed.

AI assistance was used for step-by-step explanations,
implementation guidance, debugging and documentation.


## 20. Pseudocode

See [Pseudocode](pseudocode.md) for the application logic.
