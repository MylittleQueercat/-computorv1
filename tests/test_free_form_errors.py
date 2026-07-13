import unittest

from srcs.free_form_parser import parse_equation_free, parse_term_free
from srcs.parser import ParseError


class FreeFormErrorTests(unittest.TestCase):
    def assert_parse_error(self, term: str, message: str) -> None:
        with self.assertRaisesRegex(ParseError, message):
            parse_term_free(term)

    def test_wrong_variable_name(self):
        self.assert_parse_error("4Y^2", "Invalid variable name 'Y'.*expected 'X'")

    def test_lowercase_variable_name(self):
        self.assert_parse_error("4x", "Invalid variable name 'x'.*expected 'X'")

    def test_extra_variable_name(self):
        self.assert_parse_error("X^2Y", "Invalid variable name 'Y'.*expected 'X'")

    def test_negative_power(self):
        self.assert_parse_error("X^-2", "Negative power '-2'.*not supported")

    def test_decimal_power(self):
        self.assert_parse_error("4X^1.5", "Decimal power '1.5'.*non-negative integer")

    def test_missing_power(self):
        self.assert_parse_error("X^", "Missing power after")

    def test_power_without_variable(self):
        self.assert_parse_error("4^2", "a power can only follow X")

    def test_multiple_variable_factors(self):
        self.assert_parse_error("X*X", "more than one variable factor")

    def test_multiple_multiplication_signs(self):
        self.assert_parse_error("4**X", "Invalid multiplication syntax")

    def test_multiplication_before_coefficient(self):
        self.assert_parse_error("*4X", "Invalid multiplication syntax")

    def test_malformed_coefficient(self):
        self.assert_parse_error("4..2X", "Invalid syntax in term")

    def test_multiple_equal_signs(self):
        with self.assertRaisesRegex(ParseError, "exactly one"):
            parse_equation_free("X = 2 = 1")


if __name__ == "__main__":
    unittest.main()
