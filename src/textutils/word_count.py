"""Word counting."""


def word_count(text: str) -> int:
    """Return the number of whitespace-separated words in text."""
    if not isinstance(text, str):
        raise TypeError(f"text must be str, got {type(text).__name__}")
    return len(text.split())
