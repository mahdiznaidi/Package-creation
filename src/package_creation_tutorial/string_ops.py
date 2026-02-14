"""Basic string utility functions."""


def reverse_string(s: str) -> str:
    """Return the reverse of the input string."""
    return s[::-1]


def count_vowels(s: str) -> int:
    """Count vowels in the input string."""
    vowels = "aeiouAEIOU"
    return sum(1 for char in s if char in vowels)


def capitalize_words(s: str) -> str:
    """Capitalize each word in the input string."""
    return " ".join(word.capitalize() for word in s.split())
