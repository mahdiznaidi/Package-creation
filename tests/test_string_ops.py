"""Unit tests for string_ops module."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from package_creation_tutorial.string_ops import (  # noqa: E402
    capitalize_words,
    count_vowels,
    reverse_string,
)


def test_reverse_string() -> None:
    assert reverse_string("hello") == "olleh"
    assert reverse_string("python") == "nohtyp"


def test_count_vowels() -> None:
    assert count_vowels("hello") == 2
    assert count_vowels("AEIOU") == 5
    assert count_vowels("rhythms") == 0


def test_capitalize_words() -> None:
    assert capitalize_words("hello world") == "Hello World"
    assert capitalize_words("python programming language") == "Python Programming Language"
