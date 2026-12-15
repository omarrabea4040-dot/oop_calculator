"""Unit tests for the operations and the calculator engine."""
import unittest

from calculator import Calculator
from operations import Add, Divide, Multiply, Operation, Subtract


class OperationTests(unittest.TestCase):
    def test_add(self) -> None:
        self.assertEqual(Add().execute(2, 3), 5)

    def test_subtract(self) -> None:
        self.assertEqual(Subtract().execute(2, 3), -1)

    def test_multiply(self) -> None:
        self.assertEqual(Multiply().execute(-2, 3), -6)

    def test_divide(self) -> None:
        self.assertEqual(Divide().execute(7, 2), 3.5)

    def test_divide_by_zero(self) -> None:
        with self.assertRaises(ZeroDivisionError):
            Divide().execute(1, 0)

    def test_operation_is_abstract(self) -> None:
        with self.assertRaises(TypeError):
            Operation()


class CalculatorTests(unittest.TestCase):
    def setUp(self) -> None:
        self.calc = Calculator()

    def run_keys(self, keys: str) -> str:
        self.calc.clear()
        for key in keys:
            self.calc.press(key)
        return self.calc.display

    def check(self, cases: dict) -> None:
        for keys, expected in cases.items():
            with self.subTest(keys=keys):
                self.assertEqual(self.run_keys(keys), expected)

    def test_chained_operations(self) -> None:
        self.check({"5+3*2=": "16", "9-4=*2=": "10", "8/2-1+": "3"})
        self.run_keys("5+3*2=")
        self.assertEqual(self.calc.expression, "5 + 3 × 2 =")

    def test_consecutive_operators(self) -> None:
        self.check({"5+*2=": "10", "8*/-+2=": "10", "5+=": "10"})

    def test_decimals(self) -> None:
        self.check({"0.1+0.2=": "0.3", "1..5": "1.5", ".5*4=": "2"})

    def test_clear_and_backspace(self) -> None:
        self.check({"12+3C": "0", "123⌫": "12", "7⌫⌫": "0",
                    "5+3⌫4=": "9", "2+3=⌫": "5"})

    def test_new_number_after_result(self) -> None:
        self.check({"6+2=7": "7"})
        self.assertEqual(self.calc.expression, "")

    def test_divide_by_zero_and_recovery(self) -> None:
        self.check({"7/0=": "Cannot divide by zero",
                    "8/0+": "Cannot divide by zero",
                    "7/0=+": "Cannot divide by zero",
                    "7/0=4": "4", "7/0=⌫": "0"})

    def test_overflow(self) -> None:
        big = "9" * 15
        self.run_keys(big)
        for _ in range(30):
            self.calc.press("*")
            if self.calc.has_error:
                break
            for digit in big:
                self.calc.press(digit)
        self.assertEqual(self.calc.display, "Result too large")

    def test_digit_limit(self) -> None:
        self.check({"1" * 20: "1" * 15})

    def test_invalid_input(self) -> None:
        for key in ("x", "", "12"):
            with self.subTest(key=key), self.assertRaises(ValueError):
                self.calc.press(key)


if __name__ == "__main__":
    unittest.main()
