"""
Basic usage examples for encryption-url-shortener
"""

from encryption_url_shortener import URLEncoder, encode_url


def example_simple_encoding():
    """Example of simple URL encoding"""
    print("=" * 70)
    print("SIMPLE ENCODING EXAMPLE")
    print("=" * 70)

    urls = [
        "https://www.example.com",
        "https://github.com/user/repo",
        "https://google.com",
        "http://localhost:8080/api/v1/users"
    ]

    for url in urls:
        encoded = encode_url(url)
        print(f"\nURL: {url}")
        print(f"Encoded: {encoded}")


def example_detailed_encoding():
    """Example of detailed encoding with URLEncoder class"""
    print("\n\n" + "=" * 70)
    print("DETAILED ENCODING EXAMPLE")
    print("=" * 70)

    encoder = URLEncoder()
    url = "https://www.example.com/path/to/resource?param=value"

    result = encoder.encode(url)

    print(f"\nOriginal URL: {result['original_url']}")
    print(f"Length: {len(result['original_url'])} characters")
    print("\nParts breakdown:")
    print("-" * 70)

    for i, (original, encoded) in enumerate(zip(
        result['original_parts'],
        result['encoded_parts']
    ), 1):
        print(f"Part {i}: '{original}' → '{encoded}'")

    print("\n" + "=" * 70)
    print(f"Final Encoded Result: {result['encoded_result']}")
    print("=" * 70)


def example_custom_parts():
    """Example of encoding with custom number of parts"""
    print("\n\n" + "=" * 70)
    print("CUSTOM NUMBER OF PARTS EXAMPLE")
    print("=" * 70)

    url = "https://example.com/very/long/path"

    for num_parts in [3, 5, 7, 10]:
        encoded = encode_url(url, num_parts=num_parts)
        print(f"\nParts: {num_parts} → Encoded: {encoded} (length: {len(encoded)})")


def example_error_handling():
    """Example of error handling"""
    print("\n\n" + "=" * 70)
    print("ERROR HANDLING EXAMPLE")
    print("=" * 70)

    try:
        encode_url("")
    except ValueError as e:
        print(f"\nError caught: {e}")

    print("\nSuccessfully handled empty URL error!")


if __name__ == "__main__":
    example_simple_encoding()
    example_detailed_encoding()
    example_custom_parts()
    example_error_handling()

    print("\n" + "=" * 70)
    print("All examples completed!")
    print("=" * 70)
