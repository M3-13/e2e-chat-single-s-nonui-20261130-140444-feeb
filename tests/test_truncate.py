import pytest

from textutils import truncate


def test_cut_with_suffix():
    assert truncate("Hello World", 8) == "Hello..."


def test_unchanged_when_short():
    assert truncate("Hi", 8) == "Hi"
    assert truncate("Hello", 5) == "Hello"


def test_small_max_len():
    assert truncate("Hello", 2) == "He"
    assert truncate("Hello", 0) == ""
    assert truncate("Hello", 3) == "..."


def test_negative_raises():
    with pytest.raises(ValueError):
        truncate("Hello", -1)


@pytest.mark.parametrize("bad", [None, 1, b"x", ["a"]])
def test_text_type(bad):
    with pytest.raises(TypeError):
        truncate(bad, 3)


@pytest.mark.parametrize("bad", ["3", 3.0, None, True])
def test_max_len_type(bad):
    with pytest.raises(TypeError):
        truncate("Hello", bad)


def test_messages_do_not_leak_text():
    secret = "topsecret"
    with pytest.raises(TypeError) as e:
        truncate(secret, "x")
    assert secret not in str(e.value)
    with pytest.raises(ValueError) as e2:
        truncate(secret, -1)
    assert secret not in str(e2.value)
