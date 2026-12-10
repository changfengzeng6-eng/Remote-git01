import unittest
from contextlib import redirect_stderr, redirect_stdout
from io import StringIO
from runpy import run_module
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
            calculate(7, "^", 2)

    def test_power_with_integers(self):
        self.assertEqual(calculate(2, "**", 3), 8)

    def test_power_with_negative_base(self):
        self.assertEqual(calculate(-2, "**", 3), -8)

    def test_power_with_decimals(self):
        self.assertEqual(calculate(6.25, "**", 0.5), 2.5)

    def test_zero_to_negative_power(self):
        with self.assertRaises(ZeroDivisionError):
            calculate(0, "**", -1)

    def test_modulo_with_integers(self):
        self.assertEqual(calculate(7, "%", 3), 1)

    def test_modulo_with_negative_dividend(self):
        self.assertEqual(calculate(-7, "%", 3), 2)

    def test_modulo_with_decimals(self):
        self.assertEqual(calculate(7.5, "%", 2.0), 1.5)

    def test_modulo_by_zero(self):
        with self.assertRaises(ZeroDivisionError):
            calculate(7, "%", 0)

    def test_floor_division_with_integers(self):
        self.assertEqual(calculate(7, "//", 3), 2)

    def test_floor_division_with_negative_dividend(self):
        self.assertEqual(calculate(-7, "//", 3), -3)

    def test_floor_division_with_decimals(self):
        self.assertEqual(calculate(7.5, "//", 2.0), 3.0)

    def test_floor_division_by_zero(self):
        with self.assertRaises(ZeroDivisionError):
            calculate(7, "//", 0)


class CalculatorCLITests(unittest.TestCase):
    def run_calculator(self, inputs):
        output, errors = StringIO(), StringIO()
        with patch("builtins.input", side_effect=inputs):
            with redirect_stdout(output), redirect_stderr(errors):
                exit_code = main()
        return exit_code, output.getvalue(), errors.getvalue()

    def test_module_entry_point(self):
        output, errors = StringIO(), StringIO()
        with (
            patch("sys.stdin", StringIO("7\n/\n2\n")),
            redirect_stdout(output),
            redirect_stderr(errors),
            self.assertRaises(SystemExit) as exit_context,
        ):
            run_module("calculator", run_name="__main__")

        stdout = output.getvalue()
        self.assertEqual(exit_context.exception.code, 0)
        self.assertIn("First number: ", stdout)
        self.assertTrue(stdout.endswith("Result: 3.5\n"))
        self.assertEqual(errors.getvalue(), "")

    def test_decimal_input_and_result(self):
        exit_code, output, errors = self.run_calculator(["-1.5", " + ", "4"])
        self.assertEqual((exit_code, output, errors), (0, "Result: 2.5\n", ""))

    def test_advanced_operator_results(self):
        cases = [
            (["6.25", " ** ", "0.5"], "Result: 2.5\n"),
            (["-7", "%", "3"], "Result: 2.0\n"),
            (["-7", "//", "3"], "Result: -3.0\n"),
        ]
        for inputs, expected_output in cases:
            with self.subTest(inputs=inputs):
                self.assertEqual(self.run_calculator(inputs), (0, expected_output, ""))

    def test_advanced_operator_errors(self):
        cases = [
            (["0", "**", "-1"], "Cannot divide by zero"),
            (["7", "%", "0"], "Cannot divide by zero"),
            (["7", "//", "0"], "Cannot divide by zero"),
            (["2", "**", "1024"], "Result is too large"),
        ]
        for inputs, message in cases:
            with self.subTest(inputs=inputs):
                exit_code, output, errors = self.run_calculator(inputs)
                self.assertEqual(exit_code, 1)
                self.assertEqual(output, "")
                self.assertIn(message, errors)

    def test_invalid_input(self):
        cases = [
            (["abc"], "valid, finite numbers"),
            (["1", "+", "nan"], "valid, finite numbers"),
            (["1", "^", "2"], "Invalid operator"),
            (["1", "/", "-0.0"], "Cannot divide by zero"),
            (["1", "+", EOFError], "Input ended"),
        ]
        for inputs, message in cases:
            with self.subTest(inputs=inputs):
                exit_code, output, errors = self.run_calculator(inputs)
                self.assertEqual(exit_code, 1)
                self.assertEqual(output, "")
                self.assertIn(message, errors)
