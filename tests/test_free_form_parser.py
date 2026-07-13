import unittest

from srcs.free_form_parser import (
    parse_equation_free,
    parse_side_free,
    parse_term_free,
)


class FreeFormParserTests(unittest.TestCase):
    def test_constant_is_power_zero(self):
        self.assertEqual(parse_term_free("4"), (0, 4.0))

    def test_negative_constant(self):
        self.assertEqual(parse_term_free("-4"), (0, -4.0))

    def test_bare_x(self):
        self.assertEqual(parse_term_free("X"), (1, 1.0))

    def test_negative_bare_x(self):
        self.assertEqual(parse_term_free("-X"), (1, -1.0))

    def test_explicit_coefficient_without_power(self):
        self.assertEqual(parse_term_free("4 * X"), (1, 4.0))

    def test_implicit_coefficient_without_power(self):
        self.assertEqual(parse_term_free("4X"), (1, 4.0))

    def test_omitted_coefficient_with_power(self):
        self.assertEqual(parse_term_free("X^6"), (6, 1.0))

    def test_implicit_multiplication_with_power(self):
        self.assertEqual(parse_term_free("4X^2"), (2, 4.0))

    def test_strict_format_remains_compatible(self):
        self.assertEqual(parse_term_free("4 * X^2"), (2, 4.0))

    def test_explicit_leading_plus(self):
        self.assertEqual(parse_term_free("+X^3"), (3, 1.0))

    def test_decimal_coefficient(self):
        self.assertEqual(parse_term_free(".5X^2"), (2, 0.5))

    def test_scientific_notation_coefficient(self):
        self.assertEqual(parse_term_free("1e2X"), (1, 100.0))

    def test_unordered_terms(self):
        self.assertEqual(
            parse_side_free("X^2 + 5 + 3X"),
            {2: 1.0, 0: 5.0, 1: 3.0},
        )

    def test_repeated_powers_are_combined(self):
        self.assertEqual(parse_side_free("X^2 + 5 + X^2"), {2: 2.0, 0: 5.0})

    def test_repeated_powers_with_opposite_signs(self):
        self.assertEqual(parse_side_free("4X - X + 2X"), {1: 5.0})

    def test_equation_combines_each_side(self):
        left, right = parse_equation_free("X^2 + 5 + X^2 = 4X + 1")
        self.assertEqual(left, {2: 2.0, 0: 5.0})
        self.assertEqual(right, {1: 4.0, 0: 1.0})

    def test_official_bonus_example(self):
        left, right = parse_equation_free("5 + 4 * X + X^2 = X^2")
        self.assertEqual(left, {0: 5.0, 1: 4.0, 2: 1.0})
        self.assertEqual(right, {2: 1.0})


if __name__ == "__main__":
    unittest.main()
