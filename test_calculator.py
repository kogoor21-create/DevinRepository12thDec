"""Unit tests for the calculator core. Run with: python3 -m unittest -v"""

import unittest

from calculator import add, divide, evaluate, multiply, subtract


class BasicOperationsTest(unittest.TestCase):
    def test_add(self):
        self.assertEqual(add(2, 3), 5)
        self.assertEqual(add(-1, 1), 0)
        self.assertAlmostEqual(add(0.1, 0.2), 0.3)

    def test_subtract(self):
        self.assertEqual(subtract(10, 4), 6)
        self.assertEqual(subtract(-1, -1), 0)

    def test_multiply(self):
        self.assertEqual(multiply(3, 4), 12)
        self.assertEqual(multiply(-2, 5), -10)

    def test_divide(self):
        self.assertEqual(divide(10, 2), 5)
        self.assertAlmostEqual(divide(1, 4), 0.25)

    def test_divide_by_zero(self):
        with self.assertRaises(ZeroDivisionError):
            divide(1, 0)


class EvaluateTest(unittest.TestCase):
    def test_simple_expressions(self):
        self.assertEqual(evaluate("2 + 3"), 5)
        self.assertEqual(evaluate("10 - 4"), 6)
        self.assertEqual(evaluate("3 * 4"), 12)
        self.assertEqual(evaluate("8 / 2"), 4)

    def test_operator_precedence(self):
        self.assertEqual(evaluate("2 + 3 * 4"), 14)
        self.assertEqual(evaluate("(2 + 3) * 4"), 20)
        self.assertEqual(evaluate("2 ** 3 ** 2"), 512)

    def test_float_and_unary(self):
        self.assertAlmostEqual(evaluate("1.5 * 2"), 3.0)
        self.assertEqual(evaluate("-3 + 5"), 2)
        self.assertEqual(evaluate("--3"), 3)

    def test_floor_div_and_mod(self):
        self.assertEqual(evaluate("7 // 2"), 3)
        self.assertEqual(evaluate("7 % 2"), 1)

    def test_division_by_zero(self):
        with self.assertRaises(ZeroDivisionError):
            evaluate("1 / 0")
        with self.assertRaises(ZeroDivisionError):
            evaluate("1 // 0")
        with self.assertRaises(ZeroDivisionError):
            evaluate("1 % 0")

    def test_invalid_expressions(self):
        for bad in ("", "2 +", "foo", "2 + * 3", "__import__('os')", "[1,2]"):
            with self.assertRaises(ValueError, msg=bad):
                evaluate(bad)


if __name__ == "__main__":
    unittest.main()
