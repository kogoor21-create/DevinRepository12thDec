"""Exponential operations: powers, roots, e^x, and logarithms."""

import math


def power(base: float, exponent: float) -> float:
    """Return ``base`` raised to ``exponent``."""
    if base == 0 and exponent < 0:
        raise ValueError("0 cannot be raised to a negative exponent")
    if base < 0 and not float(exponent).is_integer():
        raise ValueError(
            "negative base with non-integer exponent is undefined for real numbers"
        )
    try:
        return base ** exponent
    except OverflowError as exc:
        raise OverflowError(f"{base} ** {exponent} overflows") from exc


def square(value: float) -> float:
    """Return ``value`` squared."""
    return power(value, 2)


def cube(value: float) -> float:
    """Return ``value`` cubed."""
    return power(value, 3)


def square_root(value: float) -> float:
    """Return the square root of ``value`` (``value`` must be >= 0)."""
    if value < 0:
        raise ValueError("square_root is undefined for negative values")
    return math.sqrt(value)


def nth_root(value: float, n: int) -> float:
    """Return the ``n``-th root of ``value``.

    ``n`` must be a positive integer; even roots require ``value >= 0``.
    """
    if n <= 0:
        raise ValueError("root degree must be a positive integer")
    if value < 0 and n % 2 == 0:
        raise ValueError("even root of a negative value is undefined")
    if value < 0:
        return -((-value) ** (1.0 / n))
    return value ** (1.0 / n)


def exponential(value: float) -> float:
    """Return e raised to ``value`` (``math.exp``)."""
    try:
        return math.exp(value)
    except OverflowError as exc:
        raise OverflowError(f"e ** {value} overflows") from exc


def logarithm(value: float, base: float = math.e) -> float:
    """Return the logarithm of ``value`` in ``base`` (natural log by default)."""
    if value <= 0:
        raise ValueError("logarithm is undefined for non-positive values")
    if base <= 0 or base == 1:
        raise ValueError("logarithm base must be positive and not equal to 1")
    return math.log(value, base)
