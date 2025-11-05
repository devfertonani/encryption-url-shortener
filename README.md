# Encryption URL Shortener

[![Python Version](https://img.shields.io/badge/python-3.6+-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

A simple and efficient URL encoder that converts URLs of any length into compact 7-character Base62 codes.

## Features

- **Compact**: Converts any URL into exactly 7 characters
- **Base62 Encoding**: Uses 62 characters (0-9, a-z, A-Z)
- **Pure Python**: No external dependencies required
- **Simple API**: Easy to integrate into your projects
- **Custom Hash Function**: Built-in hash implementation for better control
- **Type Hints**: Full type annotations for better IDE support

## Installation

### From GitHub

```bash
git clone https://github.com/devfertonani/encryption-url-shortener.git
cd encryption-url-shortener
pip install -e .
```

## Quick Start

### Basic Usage

```python
from encryption_url_shortener import encode_url

# Encode a URL
url = "https://www.example.com/path/to/resource"
encoded = encode_url(url)
print(f"Encoded: {encoded}")  # Output: 7-character code
```

### Using the URLEncoder Class

```python
from encryption_url_shortener import URLEncoder

# Create encoder instance
encoder = URLEncoder()

# Get detailed encoding information
result = encoder.encode("https://github.com/user/repo")

print(f"Original URL: {result['original_url']}")
print(f"Encoded: {result['encoded_result']}")
print(f"Parts: {result['original_parts']}")
print(f"Encoded Parts: {result['encoded_parts']}")
```

### Simple Encoding

```python
from encryption_url_shortener import URLEncoder

encoder = URLEncoder()
code = encoder.encode_simple("https://google.com")
print(code)  # 7-character code
```

## API Reference

### `encode_url(url: str, num_parts: int = 7) -> str`

Convenience function to quickly encode a URL.

**Parameters:**
- `url` (str): The URL to encode
- `num_parts` (int, optional): Number of parts to split into (default: 7)

**Returns:**
- `str`: Encoded Base62 string

**Raises:**
- `ValueError`: If URL is empty

---

### `URLEncoder`

Main encoder class for converting URLs to Base62.

#### `__init__(num_parts: int = 7)`

Initialize the encoder.

**Parameters:**
- `num_parts` (int, optional): Number of parts to split the URL into (default: 7)

#### `encode(url: str) -> dict`

Encode a URL and return detailed information.

**Parameters:**
- `url` (str): The URL to encode

**Returns:**
- `dict`: Dictionary containing:
  - `original_url`: The input URL
  - `original_parts`: List of URL parts
  - `encoded_parts`: List of Base62 characters
  - `encoded_result`: Complete encoded string

**Raises:**
- `ValueError`: If URL is empty

#### `encode_simple(url: str) -> str`

Encode a URL and return only the encoded string.

**Parameters:**
- `url` (str): The URL to encode

**Returns:**
- `str`: Encoded Base62 string

---

### `hash_string(text: str) -> int`

Generate a hash value from a string.

**Parameters:**
- `text` (str): String to hash

**Returns:**
- `int`: Hash value

---

### `char_base62(num: int) -> str`

Convert a number (0-61) to a Base62 character.

**Parameters:**
- `num` (int): Number between 0 and 61

**Returns:**
- `str`: Corresponding Base62 character

## Examples

### Different URL Lengths

```python
from encryption_url_shortener import encode_url

# Short URL
print(encode_url("l"))
# Output: 0000000

# Medium URL
print(encode_url("https://google.com"))
# Output: MkB7xPq

# Long URL
print(encode_url("https://github.com/user/repo"))
# Output: Nj8QrWm

# URL with parameters
print(encode_url("http://localhost:8080/api/v1/users"))
# Output: Lp9TvXz
```

### Custom Number of Parts

```python
from encryption_url_shortener import URLEncoder

# Use 5 parts instead of 7
encoder = URLEncoder(num_parts=5)
code = encoder.encode_simple("https://example.com")
print(len(code))  # Output: 5
```

## How It Works

1. **Split**: The URL is divided into N equal parts (default: 7)
2. **Hash**: Each part is processed through a hash function to generate a number
3. **Encode**: The number is converted to a Base62 character (0-9a-zA-Z)
4. **Combine**: The characters are concatenated to form the final code

### Algorithm Details

- **Hash Function**: Custom implementation using polynomial rolling hash with modulo 2^32
- **Base62 Alphabet**: `0123456789abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ`
- **Part Calculation**: Uses `math.ceil(len(url) / num_parts)` for equal distribution

## Limitations

- **Not Reversible**: The hashing process is one-way (cannot recover original URL)
- **Collision Possible**: Different URLs may generate the same code (low probability)
- **Not Cryptographic**: This is a simple encoder, not a security tool
- **Deterministic**: Same URL always produces the same code

## Use Cases

- Visual URL shortening for presentations
- Generating unique identifiers based on URLs
- Hash algorithm studies
- Educational projects on Base62 encoding
- Quick URL comparison (same code = likely same URL)

## Development

### Setup Development Environment

```bash
git clone https://github.com/devfertonani/encryption-url-shortener.git
cd encryption-url-shortener
pip install -e ".[dev]"
```

### Running Tests

```bash
pytest tests/
```

### Code Formatting

```bash
black encryption_url_shortener/
```

### Linting

```bash
flake8 encryption_url_shortener/
```

## Project Structure

```
encryption-url-shortener/
├── encryption_url_shortener/
│   ├── __init__.py          # Package initialization
│   └── encoder.py           # Core encoding functionality
├── examples/
│   └── basic_usage.py       # Usage examples
├── tests/
│   └── test_encoder.py      # Unit tests
├── .gitignore               # Git ignore rules
├── LICENSE                  # MIT License
├── README.md                # This file
├── requirements.txt         # Development dependencies
└── setup.py                 # Package setup configuration
```

## Contributing

Contributions are welcome! Please feel free to:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

### Guidelines

- Add tests for new features
- Follow PEP 8 style guidelines
- Update documentation as needed
- Ensure all tests pass before submitting PR

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Author

**devfertonani**

- GitHub: [@devfertonani](https://github.com/devfertonani)

## Changelog

### [0.1.0] - 2025-11-05

- Initial release
- Basic URL encoding to Base62
- Support for custom number of parts
- Type hints and documentation

## Support

If you have questions or suggestions, please open an issue on GitHub!

---

⭐ **If you find this project useful, please consider giving it a star!**
