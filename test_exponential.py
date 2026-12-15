"""Tests for exponential operations. Run with: python3 -m pytest -v"""

import math

import pytest

from exponential import (
    cube,
    exponential,
    logarithm,
    nth_root,
    power,
    square,
    square_root,
)


def test_power():
    assert power(2, 3) == 8
    assert power(5, 0) == 1
    assert power(2, -2) == 0.25
    assert power(-2, 3) == -8
    assert power(1.5, 2) == 2.25


def test_power_zero_base_negative_exponent():
    with pytest.raises(ValueError):
        power(0, -1)


def test_power_overflow():
    with pytest.raises(OverflowError):
        power(10.0, 1000)


def test_square_and_cube():
    assert square(4) == 16
    assert square(-3) == 9
    assert cube(3) == 27
    assert cube(-2) == -8


def test_square_root():
    assert square_root(9) == 3.0
    assert square_root(0) == 0.0
    assert square_root(2) == pytest.approx(math.sqrt(2))


def test_square_root_negative():
    with pytest.raises(ValueError):
        square_root(-1)


def test_nth_root():
    assert nth_root(27, 3) == pytest.approx(3.0)
    assert nth_root(16, 4) == pytest.approx(2.0)
    assert nth_root(-8, 3) == pytest.approx(-2.0)
    assert nth_root(0, 5) == 0.0


def test_nth_root_invalid():
    with pytest.raises(ValueError):
        nth_root(16, 0)
    with pytest.raises(ValueError):
        nth_root(-16, 2)


def test_exponential():
    assert exponential(0) == 1.0
    assert exponential(1) == pytest.approx(math.e)
    assert exponential(2) == pytest.approx(math.e**2)


def test_exponential_overflow():
    with pytest.raises(OverflowError):
        exponential(1e308)


def test_logarithm():
    assert logarithm(math.e) == pytest.approx(1.0)
    assert logarithm(1) == 0.0
    assert logarithm(8, 2) == pytest.approx(3.0)
    assert logarithm(100, 10) == pytest.approx(2.0)


def test_logarithm_invalid():
    with pytest.raises(ValueError):
        logarithm(0)
    with pytest.raises(ValueError):
        logarithm(-5)
    with pytest.raises(ValueError):
        logarithm(10, 1)
    with pytest.raises(ValueError):
        logarithm(10, -2)


@pytest.mark.parametrize(
    "base, exponent, expected",
    [
        (2, 10, 1024),
        (0, 5, 0),
        (0, 0, 1),
        (-3, 2, 9),
        (4, 0.5, 2.0),
        (9, -0.5, 1 / 3),
        (-2, -3, -0.125),
        (2.5, 2, 6.25),
    ],
)
def test_power_parametrized(base, exponent, expected):
    assert power(base, exponent) == pytest.approx(expected)


def test_power_negative_base_fractional_exponent_returns_complex():
    result = power(-8, 1 / 3)
    assert isinstance(result, complex)
    assert abs(result) == pytest.approx(2.0)
    assert result**3 == pytest.approx(complex(-8))


@pytest.mark.parametrize(
    "value, n, expected",
    [
        (1, 1, 1.0),
        (7.5, 1, 7.5),
        (32, 5, 2.0),
        (-32, 5, -2.0),
        (1_000_000, 6, 10.0),
    ],
)
def test_nth_root_parametrized(value, n, expected):
    assert nth_root(value, n) == pytest.approx(expected)


def test_nth_root_negative_degree():
    with pytest.raises(ValueError):
        nth_root(-8, -3)


def test_square_root_fractional():
    assert square_root(0.25) == 0.5
    assert square_root(1e10) == 1e5
    assert square_root(1e-10) == pytest.approx(1e-5)


def test_square_and_cube_edge_cases():
    assert square(0) == 0
    assert square(0.5) == 0.25
    assert cube(0) == 0
    assert cube(0.5) == 0.125


def test_exponential_negative():
    assert exponential(-1) == pytest.approx(1 / math.e)
    assert exponential(-2) == pytest.approx(math.exp(-2))


@pytest.mark.parametrize(
    "value, base, expected",
    [
        (1, 10, 0.0),
        (math.e**5, math.e, 5.0),
        (27, 3, 3.0),
        (0.5, 2, -1.0),
        (1 / 16, 2, -4.0),
    ],
)
def test_logarithm_parametrized(value, base, expected):
    assert logarithm(value, base) == pytest.approx(expected)


def test_logarithm_default_base_is_e():
    assert logarithm(math.e**3) == pytest.approx(3.0)
