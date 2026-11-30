"""Text truncation."""

_SUFFIX = "..."


def truncate(text: str, max_len: int) -> str:
    """Shorten text to at most max_len characters, marking cuts with '...'."""
    if not isinstance(text, str):
        raise TypeError(f"text must be str, got {type(text).__name__}")
    if isinstance(max_len, bool) or not isinstance(max_len, int):
        raise TypeError(f"max_len must be int, got {type(max_len).__name__}")
    if max_len < 0:
        raise ValueError(f"max_len must be non-negative, got {max_len}")
    if len(text) <= max_len:
        return text
    if max_len < len(_SUFFIX):
        return text[:max_len]
    return text[: max_len - len(_SUFFIX)] + _SUFFIX
