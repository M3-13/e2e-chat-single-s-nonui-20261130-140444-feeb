import pytest

from textutils import is_palindrome


def test_sentence_palindrome():
    assert is_palindrome("A man, a plan, a canal: Panama") is True


def test_not_palindrome():
    assert is_palindrome("hello") is False


def test_empty_and_no_alnum():
    assert is_palindrome("") is True
    assert is_palindrome("!?, ") is True


def test_single_char_and_digits():
    assert is_palindrome("a") is True
    assert is_palindrome("12321") is True
    assert is_palindrome("12345") is False


@pytest.mark.parametrize("bad", [None, 123, 1.5, b"abc", ["a"]])
def test_non_str_raises_type_error(bad):
    with pytest.raises(TypeError) as exc:
        is_palindrome(bad)
    assert "abc" not in str(exc.value)
