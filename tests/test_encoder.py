"""
Unit tests for the URL encoder
"""

import pytest
from encryption_url_shortener import URLEncoder, encode_url, char_base62, hash_string


class TestCharBase62:
    """Tests for char_base62 function"""

    def test_first_character(self):
        """Test first character (0)"""
        assert char_base62(0) == '0'

    def test_last_digit(self):
        """Test last digit (9)"""
        assert char_base62(9) == '9'

    def test_first_lowercase(self):
        """Test first lowercase letter"""
        assert char_base62(10) == 'a'

    def test_last_lowercase(self):
        """Test last lowercase letter"""
        assert char_base62(35) == 'z'

    def test_first_uppercase(self):
        """Test first uppercase letter"""
        assert char_base62(36) == 'A'

    def test_last_uppercase(self):
        """Test last uppercase letter"""
        assert char_base62(61) == 'Z'

    def test_modulo_wrapping(self):
        """Test that numbers > 61 wrap around"""
        assert char_base62(62) == '0'
        assert char_base62(63) == '1'


class TestHashString:
    """Tests for hash_string function"""

    def test_empty_string(self):
        """Test hashing empty string"""
        assert hash_string("") == 0

    def test_deterministic(self):
        """Test that same string produces same hash"""
        text = "test string"
        assert hash_string(text) == hash_string(text)

    def test_different_strings(self):
        """Test that different strings produce different hashes"""
        assert hash_string("abc") != hash_string("def")

    def test_returns_integer(self):
        """Test that hash returns an integer"""
        result = hash_string("test")
        assert isinstance(result, int)

    def test_non_negative(self):
        """Test that hash is non-negative"""
        result = hash_string("test")
        assert result >= 0


class TestURLEncoder:
    """Tests for URLEncoder class"""

    def test_initialization_default(self):
        """Test default initialization"""
        encoder = URLEncoder()
        assert encoder.num_parts == 7

    def test_initialization_custom(self):
        """Test initialization with custom parts"""
        encoder = URLEncoder(num_parts=5)
        assert encoder.num_parts == 5

    def test_encode_simple_url(self):
        """Test encoding a simple URL"""
        encoder = URLEncoder()
        result = encoder.encode("https://google.com")

        assert "original_url" in result
        assert "original_parts" in result
        assert "encoded_parts" in result
        assert "encoded_result" in result
        assert len(result["encoded_result"]) == 7

    def test_encode_empty_url_raises(self):
        """Test that empty URL raises ValueError"""
        encoder = URLEncoder()
        with pytest.raises(ValueError, match="URL cannot be empty"):
            encoder.encode("")

    def test_encode_deterministic(self):
        """Test that same URL produces same result"""
        encoder = URLEncoder()
        url = "https://example.com"
        result1 = encoder.encode(url)
        result2 = encoder.encode(url)

        assert result1["encoded_result"] == result2["encoded_result"]

    def test_encode_simple_method(self):
        """Test encode_simple method"""
        encoder = URLEncoder()
        result = encoder.encode_simple("https://example.com")

        assert isinstance(result, str)
        assert len(result) == 7

    def test_encode_with_custom_parts(self):
        """Test encoding with custom number of parts"""
        encoder = URLEncoder(num_parts=5)
        result = encoder.encode("https://example.com")

        assert len(result["encoded_result"]) == 5
        assert len(result["original_parts"]) == 5
        assert len(result["encoded_parts"]) == 5

    def test_short_url(self):
        """Test encoding very short URL"""
        encoder = URLEncoder()
        result = encoder.encode("x")

        assert result["encoded_result"] is not None
        assert len(result["encoded_result"]) == 7

    def test_long_url(self):
        """Test encoding long URL"""
        encoder = URLEncoder()
        long_url = "https://example.com/" + "path/" * 100
        result = encoder.encode(long_url)

        assert len(result["encoded_result"]) == 7


class TestEncodeURL:
    """Tests for encode_url convenience function"""

    def test_basic_encoding(self):
        """Test basic URL encoding"""
        result = encode_url("https://google.com")
        assert isinstance(result, str)
        assert len(result) == 7

    def test_custom_parts(self):
        """Test encoding with custom parts"""
        result = encode_url("https://google.com", num_parts=5)
        assert len(result) == 5

    def test_empty_raises(self):
        """Test that empty URL raises ValueError"""
        with pytest.raises(ValueError):
            encode_url("")

    def test_deterministic(self):
        """Test deterministic encoding"""
        url = "https://example.com/test"
        assert encode_url(url) == encode_url(url)


class TestIntegration:
    """Integration tests"""

    def test_example_urls(self):
        """Test with example URLs from documentation"""
        test_cases = [
            "https://google.com",
            "https://github.com/user/repo",
            "http://localhost:8080/api/v1/users",
        ]

        for url in test_cases:
            result = encode_url(url)
            assert isinstance(result, str)
            assert len(result) == 7
            # Verify all characters are valid Base62
            valid_chars = set('0123456789abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ')
            assert all(c in valid_chars for c in result)

    def test_single_character_url(self):
        """Test single character URL"""
        result = encode_url("l")
        assert len(result) == 7
        # Most parts will be empty, so they should be '0'
        assert result.count('0') >= 6
