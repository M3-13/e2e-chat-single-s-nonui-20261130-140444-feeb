"""Slug generation."""

import unicodedata


def slugify(text: str) -> str:
    """Convert text to a lowercase, hyphen-separated ASCII slug."""
    if not isinstance(text, str):
        raise TypeError(f"text must be str, got {type(text).__name__}")
    out: list[str] = []
    pending = False
    for ch in unicodedata.normalize("NFKD", text):
        if ch.isascii() and ch.isalnum():
            if pending and out:
                out.append("-")
            pending = False
            out.append(ch.lower())
        elif ch.isascii() or not unicodedata.combining(ch):
            if not unicodedata.combining(ch):
                pending = True
    return "".join(out)
