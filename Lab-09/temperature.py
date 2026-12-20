"""Task 1 - Temperature converter (production code)."""

ABSOLUTE_ZERO_C = -273.15
ABSOLUTE_ZERO_F = -459.67


def _check_number(value):
    # bool is a subclass of int, so it must be rejected explicitly
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise TypeError("temperature must be a number")


def to_celsius(fahrenheit):
    """Convert Fahrenheit to Celsius."""
    _check_number(fahrenheit)
    if fahrenheit < ABSOLUTE_ZERO_F:
        raise ValueError("temperature is below absolute zero")
    return (fahrenheit - 32) * 5 / 9


def to_fahrenheit(celsius):
    """Convert Celsius to Fahrenheit."""
    _check_number(celsius)
    if celsius < ABSOLUTE_ZERO_C:
        raise ValueError("temperature is below absolute zero")
    return celsius * 9 / 5 + 32
