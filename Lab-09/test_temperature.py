"""Task 1 - Unit tests for the temperature converter (written first, TDD)."""
import unittest
from temperature import to_celsius, to_fahrenheit


class TestToCelsius(unittest.TestCase):
    def test_freezing_point(self):
        self.assertAlmostEqual(to_celsius(32), 0)

    def test_boiling_point(self):
        self.assertAlmostEqual(to_celsius(212), 100)

    def test_body_temperature(self):
        self.assertAlmostEqual(to_celsius(98.6), 37, places=5)

    def test_minus_forty_is_same_in_both_scales(self):
        self.assertAlmostEqual(to_celsius(-40), -40)

    def test_zero_fahrenheit(self):
        self.assertAlmostEqual(to_celsius(0), -17.7777778, places=5)

    def test_absolute_zero_is_allowed(self):
        self.assertAlmostEqual(to_celsius(-459.67), -273.15, places=5)

    def test_below_absolute_zero_raises(self):
        with self.assertRaises(ValueError):
            to_celsius(-500)

    def test_very_large_value(self):
        self.assertAlmostEqual(to_celsius(1e6), 555537.7777778, places=3)

    def test_returns_float(self):
        self.assertIsInstance(to_celsius(50), float)

    def test_invalid_type_raises(self):
        for bad in ("100", None, [32], True):
            with self.subTest(bad=bad):
                with self.assertRaises(TypeError):
                    to_celsius(bad)


class TestToFahrenheit(unittest.TestCase):
    def test_freezing_point(self):
        self.assertAlmostEqual(to_fahrenheit(0), 32)

    def test_boiling_point(self):
        self.assertAlmostEqual(to_fahrenheit(100), 212)

    def test_body_temperature(self):
        self.assertAlmostEqual(to_fahrenheit(37), 98.6, places=5)

    def test_minus_forty_is_same_in_both_scales(self):
        self.assertAlmostEqual(to_fahrenheit(-40), -40)

    def test_absolute_zero_is_allowed(self):
        self.assertAlmostEqual(to_fahrenheit(-273.15), -459.67, places=5)

    def test_below_absolute_zero_raises(self):
        with self.assertRaises(ValueError):
            to_fahrenheit(-300)

    def test_very_large_value(self):
        self.assertAlmostEqual(to_fahrenheit(1e6), 1800032)

    def test_returns_float(self):
        self.assertIsInstance(to_fahrenheit(20), float)

    def test_invalid_type_raises(self):
        for bad in ("100", None, [0], False):
            with self.subTest(bad=bad):
                with self.assertRaises(TypeError):
                    to_fahrenheit(bad)


class TestRoundTrip(unittest.TestCase):
    def test_round_trip_returns_original(self):
        for value in (-40, 0, 36.6, 100, 451):
            with self.subTest(value=value):
                self.assertAlmostEqual(to_fahrenheit(to_celsius(value)), value)


if __name__ == "__main__":
    unittest.main()
