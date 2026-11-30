"""Word order reversal."""


def reverse_words(text: str) -> str:
    """Return text with its words in reverse order, joined by single spaces."""
    if not isinstance(text, str):
        raise TypeError(f"text must be str, got {type(text).__name__}")
    return " ".join(reversed(text.split()))
