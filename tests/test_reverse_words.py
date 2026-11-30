import pytest

from textutils.reverse_words import reverse_words


def test_basic_and_multiple_spaces():
    assert reverse_words("one two  three") == "three two one"


def test_single_word():
    assert reverse_words("hello") == "hello"


@pytest.mark.parametrize("text", ["", "   ", "\t\n"])
def test_empty_or_whitespace(text):
    assert reverse_words(text) == ""


@pytest.mark.parametrize("bad", [None, 5, 1.5, b"a b", ["a"]])
def test_type_error(bad):
    with pytest.raises(TypeError) as exc:
        reverse_words(bad)
    assert type(bad).__name__ in str(exc.value)


def test_error_message_has_no_input():
    with pytest.raises(TypeError) as exc:
        reverse_words(b"secret words")
    assert "secret" not in str(exc.value)
