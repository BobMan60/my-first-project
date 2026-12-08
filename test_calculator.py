"""Automated tests for the calculator module."""

import math
import unittest

from calculator import calculate, read_number
from unittest.mock import patch


class CalculateTests(unittest.TestCase):
    def test_addition(self):
        self.assertEqual(calculate(2, "+", 3), 5)

    def test_subtraction(self):
        self.assertEqual(calculate(8, "-", 3), 5)

    def test_multiplication(self):
        self.assertEqual(calculate(4, "*", 3), 12)

    def test_division(self):
        self.assertEqual(calculate(9, "/", 3), 3)

    def test_floor_division(self):
        self.assertEqual(calculate(10, "//", 3), 3)

    def test_modulo(self):
        self.assertEqual(calculate(10, "%", 3), 1)

    def test_exponent(self):
        self.assertEqual(calculate(2, "**", 3), 8)

    def test_decimal_calculation(self):
        self.assertAlmostEqual(calculate(0.1, "+", 0.2), 0.3)

    def test_division_by_zero_raises_error(self):
        with self.assertRaises(ZeroDivisionError):
            calculate(5, "/", 0)

    def test_modulo_by_zero_raises_error(self):
        with self.assertRaises(ZeroDivisionError):
            calculate(5, "%", 0)

    def test_unknown_operator_raises_error(self):
        with self.assertRaises(ValueError):
            calculate(5, "^", 2)

    def test_non_finite_input_is_rejected(self):
        with self.assertRaises(ValueError):
            calculate(math.inf, "+", 1)

    def test_complex_result_is_rejected(self):
        with self.assertRaises(ValueError):
            calculate(-4, "**", 0.5)

    def test_overflow_is_reported_cleanly(self):
        with self.assertRaises(ValueError):
            calculate(10, "**", 10000)


class ReadNumberTests(unittest.TestCase):
    @patch("builtins.input", return_value="12.5")
    def test_reads_a_number(self, mocked_input):
        self.assertEqual(read_number("Number: "), 12.5)
        mocked_input.assert_called_once_with("Number: ")

    @patch("builtins.input", return_value="not-a-number")
    def test_rejects_invalid_text(self, _mocked_input):
        with self.assertRaises(ValueError):
            read_number("Number: ")

    @patch("builtins.input", return_value="nan")
    def test_rejects_non_finite_number(self, _mocked_input):
        with self.assertRaises(ValueError):
            read_number("Number: ")


if __name__ == "__main__":
    unittest.main()
