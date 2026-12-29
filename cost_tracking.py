# GPT-4o mini pricing in USD per million tokens

INPUT_RATE = 0.15
CACHED_INPUT_RATE = 0.075
OUTPUT_RATE = 0.60


def calculate_cost(input_tokens, output_tokens, cached_tokens=0):

    uncached_tokens = input_tokens - cached_tokens

    input_cost = (
        uncached_tokens * INPUT_RATE
    ) / 1_000_000

    cached_cost = (
        cached_tokens * CACHED_INPUT_RATE
    ) / 1_000_000

    output_cost = (
        output_tokens * OUTPUT_RATE
    ) / 1_000_000

    return input_cost + cached_cost + output_cost


# Test the calculation
if __name__ == "__main__":

    cost = calculate_cost(1000, 200)

    print("COST TRACKING TEST")
    print("Input tokens: 1000")
    print("Output tokens: 200")
    print(f"Estimated cost: ${cost:.6f}")