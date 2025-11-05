"""
URL Encoder module - Core functionality for encoding URLs to Base62
"""

import math
from typing import Dict, List


def char_base62(num: int) -> str:
    """
    Convert a number (0-61) to a single Base62 character.
    Uses: 0-9, a-z, A-Z (total of 62 characters) 

    Args:
        num: Integer between 0 and 61

    Returns:
        Single Base62 character
    """
    chars = '0123456789abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ'
    return chars[num % 62]


def hash_string(text: str) -> int:
    """
    Generate a simple hash from a string to reduce it to a number.

    Args:
        text: String to hash

    Returns:
        Hash value as integer
    """
    if not text:
        return 0

    hash_value = 0
    for char in text:
        hash_value = (hash_value * 31 + ord(char)) % (2**32)

    return hash_value


class URLEncoder:
    """
    URL Encoder class for encoding URLs into compact Base62 codes.

    This encoder splits a URL into 7 parts and converts each part
    into a single Base62 character, resulting in a 7-character code.
    """

    def __init__(self, num_parts: int = 7):
        """
        Initialize the URLEncoder.

        Args:
            num_parts: Number of parts to split the URL into (default: 7)
        """
        self.num_parts = num_parts

    def encode(self, url: str) -> Dict[str, any]:
        """
        Encode a URL into Base62 format.

        Args:
            url: The URL to encode

        Returns:
            Dictionary containing:
                - original_url: The input URL
                - original_parts: List of URL parts
                - encoded_parts: List of Base62 characters
                - encoded_result: Complete encoded string

        Raises:
            ValueError: If URL is empty
        """
        if not url:
            raise ValueError("URL cannot be empty")

        # Calculate size of each part
        length = len(url)
        part_size = math.ceil(length / self.num_parts)

        original_parts: List[str] = []
        encoded_parts: List[str] = []

        # Split URL into parts
        for i in range(self.num_parts):
            start = i * part_size
            end = min((i + 1) * part_size, length)

            # Get URL part
            part = url[start:end]
            original_parts.append(part)

            # Convert part to a single Base62 character
            if part:
                hash_value = hash_string(part)
                character = char_base62(hash_value)
                encoded_parts.append(character)
            else:
                encoded_parts.append('0')

        return {
            "original_url": url,
            "original_parts": original_parts,
            "encoded_parts": encoded_parts,
            "encoded_result": ''.join(encoded_parts)
        }

    def encode_simple(self, url: str) -> str:
        """
        Encode a URL and return only the encoded result string.

        Args:
            url: The URL to encode

        Returns:
            Encoded Base62 string

        Raises:
            ValueError: If URL is empty
        """
        return self.encode(url)["encoded_result"]


def encode_url(url: str, num_parts: int = 7) -> str:
    """
    Convenience function to encode a URL quickly.

    Args:
        url: The URL to encode
        num_parts: Number of parts to split into (default: 7)

    Returns:
        Encoded Base62 string

    Raises:
        ValueError: If URL is empty
    """
    encoder = URLEncoder(num_parts=num_parts)
    return encoder.encode_simple(url)
