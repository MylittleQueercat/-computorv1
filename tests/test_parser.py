import unittest

from srcs.parser import ParseError, parse_equation, parse_side, parse_term


class ParserTests(unittest.TestCase):
    def test_parse_term_with_integer_coefficient(self):
        self.assertEqual(parse_term("5 * X^0"), (0, 5.0))

    def test_parse_term_with_negative_decimal_coefficient(self):
        self.assertEqual(parse_term("-9.3 * X^2"), (2, -9.3))

    def test_parse_term_accepts_no_spaces(self):
        self.assertEqual(parse_term("5*X^1"), (1, 5.0))

    def test_parse_term_accepts_multiple_spaces(self):
        self.assertEqual(parse_term("5   *   X^1"), (1, 5.0))

    def test_parse_term_accepts_decimal_without_integer_part(self):
        self.assertEqual(parse_term(".5 * X^0"), (0, 0.5))

    def test_parse_side_with_default_leading_positive_sign(self):
        self.assertEqual(
            parse_side("5 * X^0 + 4 * X^1"),
            {0: 5.0, 1: 4.0},
        )

    def test_parse_side_with_explicit_leading_positive_sign(self):
        self.assertEqual(
            parse_side("+5 * X^0 - 4 * X^1"),
            {0: 5.0, 1: -4.0},
        )

    def test_parse_side_with_negative_first_term(self):
        self.assertEqual(
            parse_side("-5 * X^0 + 4 * X^1"),
            {0: -5.0, 1: 4.0},
        )

    def test_parse_side_with_decimal_coefficients(self):
        self.assertEqual(
            parse_side("0.5 * X^0 - 9.3 * X^2"),
            {0: 0.5, 2: -9.3},
        )

    def test_parse_side_combines_like_terms_on_same_side(self):
        self.assertEqual(
            parse_side("5 * X^0 - 2 * X^0 + 3 * X^1"),
            {0: 3.0, 1: 3.0},
        )

    def test_parse_equation(self):
        left, right = parse_equation(
            "5 * X^0 + 4 * X^1 - 9.3 * X^2 = 1 * X^0"
        )
        self.assertEqual(left, {0: 5.0, 1: 4.0, 2: -9.3})
        self.assertEqual(right, {0: 1.0})

    def test_parse_equation_rejects_missing_equal_sign(self):
        with self.assertRaises(ParseError):
            parse_equation("5 * X^0 + 4 * X^1")

    def test_parse_equation_rejects_multiple_equal_signs(self):
        with self.assertRaises(ParseError):
            parse_equation("5 * X^0 = 4 * X^1 = 1 * X^0")

    def test_parse_equation_rejects_empty_right_side(self):
        with self.assertRaises(ParseError):
            parse_equation("5 * X^0 =")

    def test_parse_equation_rejects_empty_left_side(self):
        with self.assertRaises(ParseError):
            parse_equation("= 5 * X^0")

    def test_parse_equation_rejects_requested_multiple_equal_signs_case(self):
        with self.assertRaises(ParseError):
            parse_equation("5 * X^1 = 3 * X^1 = 2 * X^0")

    def test_parse_side_rejects_empty_string(self):
        with self.assertRaises(ParseError):
            parse_side("")

    def test_parse_term_rejects_missing_multiplication_sign(self):
        with self.assertRaises(ParseError):
            parse_term("5 X^0")

    def test_parse_term_rejects_omitted_coefficient(self):
        with self.assertRaises(ParseError):
            parse_term("X^0")

    def test_parse_term_rejects_multiple_variable_factors(self):
        with self.assertRaises(ParseError):
            parse_term("5 * X^1 * X^2")

    def test_parse_term_rejects_invalid_variable_name(self):
        with self.assertRaises(ParseError):
            parse_term("5 * Y^1")

    def test_parse_term_rejects_negative_power(self):
        with self.assertRaises(ParseError):
            parse_term("5 * X^-1")


if __name__ == "__main__":
    unittest.main()
