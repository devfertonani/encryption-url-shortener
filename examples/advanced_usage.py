"""
Advanced usage examples for encryption-url-shortener
"""

from encryption_url_shortener import URLEncoder, encode_url, hash_string, char_base62


def example_batch_encoding():
    """Example of encoding multiple URLs in batch"""
    print("=" * 70)
    print("BATCH ENCODING EXAMPLE")
    print("=" * 70)

    urls = [
        "https://www.example.com",
        "https://github.com/devfertonani/repo",
        "https://stackoverflow.com/questions/12345",
        "https://api.example.com/v1/users/123",
        "https://docs.python.org/3/library/typing.html"
    ]

    encoder = URLEncoder()
    results = {}

    for url in urls:
        encoded = encoder.encode_simple(url)
        results[url] = encoded

    print("\nBatch encoding results:")
    print("-" * 70)
    for url, encoded in results.items():
        print(f"{encoded} → {url}")

    return results


def example_collision_detection():
    """Example of detecting potential collisions"""
    print("\n\n" + "=" * 70)
    print("COLLISION DETECTION EXAMPLE")
    print("=" * 70)

    urls = [
        "https://example.com/page1",
        "https://example.com/page2",
        "https://example.com/page3",
        "https://different.com/test",
        "https://another.com/path"
    ]

    encoder = URLEncoder()
    encoded_map = {}

    print("\nChecking for collisions...")
    for url in urls:
        encoded = encoder.encode_simple(url)

        if encoded in encoded_map:
            print(f"\n⚠️  COLLISION DETECTED!")
            print(f"   Code: {encoded}")
            print(f"   URL 1: {encoded_map[encoded]}")
            print(f"   URL 2: {url}")
        else:
            encoded_map[encoded] = url
            print(f"✓ {encoded} → {url}")

    print(f"\nTotal URLs: {len(urls)}")
    print(f"Unique codes: {len(encoded_map)}")


def example_hash_analysis():
    """Example of analyzing hash distribution"""
    print("\n\n" + "=" * 70)
    print("HASH ANALYSIS EXAMPLE")
    print("=" * 70)

    test_strings = [
        "https://",
        "http://",
        "www.",
        ".com",
        ".org",
        "/api/",
        "/v1/"
    ]

    print("\nCommon URL parts and their hashes:")
    print("-" * 70)
    for string in test_strings:
        hash_val = hash_string(string)
        char = char_base62(hash_val)
        print(f"'{string:10s}' → Hash: {hash_val:10d} → Char: {char}")


def example_url_comparison():
    """Example of using encoder for URL comparison"""
    print("\n\n" + "=" * 70)
    print("URL COMPARISON EXAMPLE")
    print("=" * 70)

    url_pairs = [
        ("https://example.com", "https://example.com"),
        ("https://example.com", "https://example.com/"),
        ("http://example.com", "https://example.com"),
        ("https://example.com/page", "https://example.com/PAGE"),
    ]

    print("\nComparing URL pairs using encoded values:")
    print("-" * 70)

    for url1, url2 in url_pairs:
        code1 = encode_url(url1)
        code2 = encode_url(url2)
        match = "✓ MATCH" if code1 == code2 else "✗ DIFFERENT"

        print(f"\nURL 1: {url1}")
        print(f"URL 2: {url2}")
        print(f"Code 1: {code1}")
        print(f"Code 2: {code2}")
        print(f"Result: {match}")


def example_variable_length_encoding():
    """Example of variable-length encoding"""
    print("\n\n" + "=" * 70)
    print("VARIABLE LENGTH ENCODING EXAMPLE")
    print("=" * 70)

    url = "https://github.com/devfertonani/encryption-url-shortener"

    print(f"\nOriginal URL: {url}")
    print(f"Length: {len(url)} characters\n")
    print("Encoding with different part sizes:")
    print("-" * 70)

    for parts in [3, 5, 7, 10, 15]:
        encoded = encode_url(url, num_parts=parts)
        compression_ratio = (len(encoded) / len(url)) * 100
        print(f"Parts: {parts:2d} → Code: {encoded:15s} (compression: {compression_ratio:.1f}%)")


def example_url_categorization():
    """Example of categorizing URLs by their encoded prefixes"""
    print("\n\n" + "=" * 70)
    print("URL CATEGORIZATION EXAMPLE")
    print("=" * 70)

    urls = [
        "https://github.com/user1/repo1",
        "https://github.com/user2/repo2",
        "https://stackoverflow.com/question1",
        "https://stackoverflow.com/question2",
        "https://docs.python.org/page1",
        "https://docs.python.org/page2",
    ]

    encoder = URLEncoder()
    categories = {}

    for url in urls:
        result = encoder.encode(url)
        # Use first 3 characters as category
        category = result['encoded_result'][:3]

        if category not in categories:
            categories[category] = []
        categories[category].append(url)

    print("\nURLs grouped by encoding prefix (first 3 chars):")
    print("-" * 70)
    for category, url_list in categories.items():
        print(f"\nCategory '{category}':")
        for url in url_list:
            print(f"  - {url}")


if __name__ == "__main__":
    example_batch_encoding()
    example_collision_detection()
    example_hash_analysis()
    example_url_comparison()
    example_variable_length_encoding()
    example_url_categorization()

    print("\n" + "=" * 70)
    print("All advanced examples completed!")
    print("=" * 70)
