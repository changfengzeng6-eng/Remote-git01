import unittest
from contextlib import redirect_stderr, redirect_stdout
from io import StringIO
from unittest.mock import patch

from calculator import calculate, main


class CalculateTests(unittest.TestCase):
    def test_addition(self):
        self.assertEqual(calculate(2, "+", 3), 5)

    def test_subtraction(self):
        self.assertEqual(calculate(2, "-", 3), -1)

    def test_multiplication(self):
        self.assertEqual(calculate(-2, "*", 3), -6)

    def test_division(self):
        self.assertEqual(calculate(7, "/", 2), 3.5)

    def test_division_by_zero(self):
        with self.assertRaises(ZeroDivisionError):
            calculate(7, "/", 0)

    def test_invalid_operator(self):
        with self.assertRaises(ValueError):
            calculate(7, "%", 2)


class CalculatorCLITests(unittest.TestCase):
    def run_calculator(self, inputs):
        output, errors = StringIO(), StringIO()
        with patch("builtins.input", side_effect=inputs):
            with redirect_stdout(output), redirect_stderr(errors):
                exit_code = main()
        return exit_code, output.getvalue(), errors.getvalue()

    def test_decimal_input_and_result(self):
        exit_code, output, errors = self.run_calculator(["-1.5", " + ", "4"])
        self.assertEqual((exit_code, output, errors), (0, "Result: 2.5\n", ""))

    def test_invalid_input(self):
        cases = [
            (["abc"], "valid, finite numbers"),
            (["1", "+", "nan"], "valid, finite numbers"),
            (["1", "%", "2"], "Invalid operator"),
            (["1", "/", "-0.0"], "Cannot divide by zero"),
            (["1", "+", EOFError], "Input ended"),
        ]
        for inputs, message in cases:
            with self.subTest(inputs=inputs):
                exit_code, output, errors = self.run_calculator(inputs)
                self.assertEqual(exit_code, 1)
                self.assertEqual(output, "")
                self.assertIn(message, errors)
