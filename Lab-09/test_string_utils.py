"""Task 2 - Unit tests for string utilities (written first, TDD)."""
import unittest
from string_utils import reverse_string, is_palindrome, count_vowels


class TestReverseString(unittest.TestCase):
    def test_simple_word(self):
        self.assertEqual(reverse_string("hello"), "olleh")

    def test_empty_string(self):
        self.assertEqual(reverse_string(""), "")

    def test_single_character(self):
        self.assertEqual(reverse_string("a"), "a")

    def test_with_spaces_and_punctuation(self):
        self.assertEqual(reverse_string("ab cd!"), "!dc ba")

    def test_preserves_case(self):
        self.assertEqual(reverse_string("AbC"), "CbA")

    def test_palindrome_unchanged(self):
        self.assertEqual(reverse_string("level"), "level")

    def test_double_reverse_returns_original(self):
        self.assertEqual(reverse_string(reverse_string("Python 3")), "Python 3")

    def test_non_string_raises(self):
        for bad in (123, None, ["a"]):
            with self.subTest(bad=bad):
                with self.assertRaises(TypeError):
                    reverse_string(bad)


class TestIsPalindrome(unittest.TestCase):
    def test_simple_palindrome(self):
        self.assertTrue(is_palindrome("madam"))

    def test_not_a_palindrome(self):
        self.assertFalse(is_palindrome("hello"))

    def test_ignores_case(self):
        self.assertTrue(is_palindrome("Racecar"))

    def test_ignores_spaces_and_punctuation(self):
        self.assertTrue(is_palindrome("A man, a plan, a canal: Panama"))

    def test_empty_string_is_palindrome(self):
        self.assertTrue(is_palindrome(""))

    def test_single_character(self):
        self.assertTrue(is_palindrome("x"))

    def test_only_punctuation(self):
        self.assertTrue(is_palindrome("?!,"))

    def test_numeric_palindrome(self):
        self.assertTrue(is_palindrome("12321"))
        self.assertFalse(is_palindrome("12345"))

    def test_almost_palindrome(self):
        self.assertFalse(is_palindrome("abca"))

    def test_non_string_raises(self):
        with self.assertRaises(TypeError):
            is_palindrome(12321)


class TestCountVowels(unittest.TestCase):
    def test_simple_word(self):
        self.assertEqual(count_vowels("hello"), 2)

    def test_all_vowels(self):
        self.assertEqual(count_vowels("aeiou"), 5)

    def test_uppercase_vowels(self):
        self.assertEqual(count_vowels("AEIOU"), 5)

    def test_mixed_case(self):
        self.assertEqual(count_vowels("Python Programming"), 4)

    def test_no_vowels(self):
        self.assertEqual(count_vowels("rhythm"), 0)

    def test_empty_string(self):
        self.assertEqual(count_vowels(""), 0)

    def test_ignores_digits_and_symbols(self):
        self.assertEqual(count_vowels("a1e2i3o4u5!@#"), 5)

    def test_y_is_not_a_vowel(self):
        self.assertEqual(count_vowels("sky"), 0)

    def test_non_string_raises(self):
        with self.assertRaises(TypeError):
            count_vowels(None)


if __name__ == "__main__":
    unittest.main()
