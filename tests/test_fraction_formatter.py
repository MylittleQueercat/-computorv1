import unittest
from fractions import Fraction

from srcs.fraction_formatter import format_solution_with_fraction


class FractionFormatterTests(unittest.TestCase):
    def linear_result(self, a, b) -> dict:
        return {
            "type": "degree_one",
            "a": a,
            "b": b,
            "solution": -b / a,
        }

    def test_reduces_fraction(self):
        self.assertEqual(
            format_solution_with_fraction(self.linear_result(14.0, 2.0)),
            "The solution is:\nx = -1/7 ≈ -0.142857",
        )

    def test_reduces_fraction_with_common_factor(self):
        self.assertEqual(
            format_solution_with_fraction(self.linear_result(6.0, -4.0)),
            "The solution is:\nx = 2/3 ≈ 0.666667",
        )

    def test_negative_denominator_is_normalized(self):
        self.assertEqual(
            format_solution_with_fraction(self.linear_result(-8.0, -2.0)),
            "The solution is:\nx = -1/4 ≈ -0.25",
        )

    def test_integer_result_does_not_show_fraction_or_approximation(self):
        self.assertEqual(
            format_solution_with_fraction(self.linear_result(2.0, -4.0)),
            "The solution is:\nx = 2",
        )

    def test_decimal_coefficient_falls_back_to_normal_output(self):
        self.assertEqual(
            format_solution_with_fraction(self.linear_result(9.3, 1.0)),
            "The solution is:\n-0.107527",
        )

    def test_exact_fraction_coefficients_are_supported(self):
        result = self.linear_result(Fraction(3, 2), Fraction(1, 4))
        self.assertEqual(
            format_solution_with_fraction(result),
            "The solution is:\nx = -1/6 ≈ -0.166667",
        )

    def test_degree_zero_identity_uses_existing_message(self):
        self.assertEqual(
            format_solution_with_fraction({"type": "identity"}),
            "All real numbers are solutions.",
        )

    def test_degree_zero_no_solution_uses_existing_message(self):
        self.assertEqual(
            format_solution_with_fraction({"type": "no_solution"}),
            "There is no solution.",
        )


if __name__ == "__main__":
    unittest.main()
