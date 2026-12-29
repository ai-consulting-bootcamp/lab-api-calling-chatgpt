# Lab M1.05 - Pseudocode

## 1. Environment Verification

START

CHECK Python version
CHECK active Conda environment
CHECK required dependencies

IF dependencies are missing
    INSTALL required dependencies
END IF

LOAD API credentials from environment file

## 2. Dataset Preparation

LOAD fashion product dataset
SELECT a subset of 20 products

FOR each selected product
    EXTRACT product metadata
    ASSIGN simulated price
    SAVE product image locally
    STORE product metadata
END FOR

SAVE metadata as JSON

## 3. Image Encoding

FUNCTION encode_image

    RECEIVE image path

    IF image does not exist
        RAISE error
    END IF

    OPEN image
    CONVERT image into Base64
    RETURN encoded image

END FUNCTION

## 4. Prompt Engineering

FUNCTION create_prompt

    RECEIVE product metadata
    RECEIVE tone
    RECEIVE language level
    RECEIVE target audience

    DEFINE product listing requirements
    DEFINE accuracy rules
    DEFINE JSON output structure

    COMBINE instructions and metadata

    RETURN prompt

END FUNCTION

## 5. AI Product Listing Generation

FUNCTION generate_listing

    ENCODE product image
    CREATE structured prompt

    SEND prompt and image to OpenAI API

    IF response is incomplete
        RAISE error
    END IF

    CONVERT response into JSON

    RETURN product listing

END FUNCTION

## 6. Listing Validation

FUNCTION validate_listing

    CHECK title length
    CHECK description word count
    CHECK number of features
    CHECK number of SEO keywords

    RETURN validation results

END FUNCTION

## 7. Batch Processing

CREATE empty results list
CREATE empty error list

FOR each selected product

    TRY
        GENERATE product listing
        VALIDATE listing
        STORE result

    IF an error occurs
        RECORD error
        CONTINUE with next product
    END TRY

END FOR

SAVE results as JSON
SAVE errors as JSON

## 8. Error Handling Tests

SIMULATE missing image
CHECK expected error

SIMULATE invalid JSON response
CHECK expected error

SIMULATE API failure
CHECK expected error

DISPLAY test results

## 9. Multi-image Analysis

LOAD personal product photographs
CORRECT image orientation
RESIZE copies
PRESERVE original photographs

DEFINE single-image experiment
DEFINE three-image experiment

FOR each experiment
    ENCODE selected images
    SEND images with identical prompt
    GENERATE product listing
    VALIDATE listing
    RECORD token usage
    CALCULATE estimated cost
END FOR

COMPARE both results
SAVE comparison report

## 10. Style Comparison

DEFINE formal writing style
DEFINE casual writing style

FOR each style
    GENERATE listing for same product
    VALIDATE result
    RECORD token usage
    CALCULATE estimated cost
END FOR

SAVE style comparison

## 11. Cost Tracking

FUNCTION calculate_cost

    RECEIVE input tokens
    RECEIVE output tokens
    RECEIVE cached tokens

    CALCULATE uncached input tokens
    APPLY configured token prices
    CALCULATE estimated total cost

    RETURN estimated cost

END FUNCTION

## 12. Quality Scoring

FUNCTION score_listing

    SET score to zero

    FOR each validation check
        IF check passes
            ADD 25 points
        END IF
    END FOR

    IF score is below 100
        FLAG listing for review
    END IF

    RETURN score and review status

END FUNCTION

## 13. Corrective Regeneration

FOR each failed style listing

    IDENTIFY failed requirements
    CREATE corrective feedback
    REGENERATE listing once
    VALIDATE new listing
    CALCULATE new score

    IF validation still fails
        KEEP human review flag
    END IF

    SAVE comparison

END FOR

## 14. Catalogue Export

LOAD successful product listings

FOR each product
    CHECK format validation

    IF listing passes
        GENERATE unique SKU
        INCLUDE product metadata
        ASSIGN draft status
        REQUIRE human review
        ADD product to catalogue
    END IF

END FOR

EXPORT catalogue as CSV
EXPORT catalogue as JSON

## 15. Catalogue Interface

LOAD product catalogue

FOR each product
    DISPLAY image
    DISPLAY title
    DISPLAY category and SKU
    DISPLAY simulated price
    DISPLAY format score
    DISPLAY human review status
    INCLUDE expandable description
END FOR

ENABLE search by title and metadata
PROVIDE CSV and JSON export links

GENERATE local HTML preview

END

