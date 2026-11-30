import time

import pytest

from textutils import slugify


def test_basic() -> None:
    assert slugify("Hello, World!") == "hello-world"


def test_accents() -> None:
    assert slugify("  Crème   Brûlée  ") == "creme-brulee"


def test_no_alnum() -> None:
    assert slugify("!!!") == ""
    assert slugify("") == ""


@pytest.mark.parametrize("bad", [None, 1, b"x", ["a"]])
def test_type_error(bad: object) -> None:
    with pytest.raises(TypeError):
        slugify(bad)


def test_error_message_hides_input() -> None:
    with pytest.raises(TypeError) as e:
        slugify(b"secret")
    assert "secret" not in str(e.value)


def test_large_special_chars_fast() -> None:
    s = "!-" * 512 * 1024
    start = time.perf_counter()
    assert slugify(s) == ""
    assert time.perf_counter() - start < 1
