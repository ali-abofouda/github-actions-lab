import pytest

from src.greeter import greet


def test_greet_valid_name() -> None:
    assert greet("test") == "Hello test"


def test_greet_strips_whitespace() -> None:
    assert greet("  Ali  ") == "Hello Ali"


def test_greet_empty_raises() -> None:
    with pytest.raises(ValueError):
        greet("   ")
