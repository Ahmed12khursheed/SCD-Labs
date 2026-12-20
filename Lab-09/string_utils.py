"""Task 2 - String utilities (production code)."""

VOWELS = set("aeiouAEIOU")


def _check_string(s):
    if not isinstance(s, str):
        raise TypeError("input must be a string")


def reverse_string(s):
    """Return s reversed."""
    _check_string(s)
    return s[::-1]


def is_palindrome(s):
    """True if s reads the same both ways, ignoring case, spaces and punctuation."""
    _check_string(s)
    cleaned = [ch.lower() for ch in s if ch.isalnum()]
    return cleaned == cleaned[::-1]


def count_vowels(s):
    """Return the number of vowels (a, e, i, o, u - either case) in s."""
    _check_string(s)
    return sum(1 for ch in s if ch in VOWELS)
