"""Palindrome check."""


def is_palindrome(text: str) -> bool:
    """Return True if text reads the same forwards and backwards.

    Only alphanumeric characters count, compared case-insensitively.
    """
    if not isinstance(text, str):
        raise TypeError(f"text must be str, got {type(text).__name__}")
    chars = [c.casefold() for c in text if c.isalnum()]
    return chars == chars[::-1]
