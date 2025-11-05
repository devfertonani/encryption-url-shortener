"""
Encryption URL Shortener - A simple URL encoder using Base62
"""

from .encoder import URLEncoder, encode_url, char_base62, hash_string

__version__ = "0.1.0"
__author__ = "devfertonani"
__all__ = ["URLEncoder", "encode_url", "char_base62", "hash_string"]
