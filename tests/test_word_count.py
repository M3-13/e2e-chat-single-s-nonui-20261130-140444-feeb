from typing import Any

import pytest

import textutils
from textutils import word_count


def test_package_exports_all_functions() -> None:
    for name in ("slugify", "truncate", "word_count", "is_palindrome", "reverse_words"):
        assert callable(getattr(textutils, name))


def test_counts_words_with_repeated_spaces() -> None:
    assert word_count("one two  three") == 3


def test_empty_and_blank_are_zero() -> None:
    assert word_count("") == 0
    assert word_count("   ") == 0


def test_other_whitespace_separates_words() -> None:
    assert word_count("a\tb\nc") == 3


@pytest.mark.parametrize("value", [None, 5, 1.5, b"abc", ["a"]])
def test_non_str_raises_type_error(value: Any) -> None:
    with pytest.raises(TypeError) as exc:
        word_count(value)
    assert type(value).__name__ in str(exc.value)
