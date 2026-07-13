import unittest

from srcs.formatter import (
    format_degree,
    format_number,
    format_reduced_form,
    format_solution,
)


class FormatterTests(unittest.TestCase):
    def test_format_number_integer_float(self):
        self.assertEqual(format_number(4.0), "4")

    def test_format_number_negative_integer_float(self):
        self.assertEqual(format_number(-1.0), "-1")

    def test_format_number_rounds_to_six_decimals(self):
        self.assertEqual(format_number(0.142857142857), "0.142857")

    def test_format_number_keeps_significant_decimal(self):
        self.assertEqual(format_number(9.3), "9.3")

    def test_format_number_removes_negative_zero(self):
        self.assertEqual(format_number(-0.0), "0")

    def test_format_reduced_form_orders_terms_and_formats_signs(self):
        self.assertEqual(
            format_reduced_form({2: -9.3, 0: 4.0, 1: 4.0}),
            "4 * X^0 + 4 * X^1 - 9.3 * X^2 = 0",
        )

    def test_format_reduced_form_skips_zero_coefficients(self):
        self.assertEqual(
            format_reduced_form({0: 0.0, 1: -2.0, 2: 0.0}),
            "-2 * X^1 = 0",
        )

    def test_format_reduced_form_zero_polynomial(self):
        self.assertEqual(format_reduced_form({}), "0 = 0")

    def test_format_degree(self):
        self.assertEqual(format_degree(2), "Polynomial degree: 2")

    def test_format_identity_solution(self):
        self.assertEqual(
            format_solution({"type": "identity"}),
            "All real numbers are solutions.",
        )

    def test_format_no_solution(self):
        self.assertEqual(
            format_solution({"type": "no_solution"}),
            "There is no solution.",
        )

    def test_format_degree_one_solution(self):
        self.assertEqual(
            format_solution({"type": "degree_one", "solution": -1.0}),
            "The solution is:\n-1",
        )

    def test_format_degree_two_positive_solution(self):
        self.assertEqual(
            format_solution(
                {
                    "type": "degree_two",
                    "discriminant_case": "positive",
                    "x1": 0.9052389,
                    "x2": -0.4751314,
                }
            ),
            (
                "Discriminant is strictly positive, the two solutions are:\n"
                "0.905239\n"
                "-0.475131"
            ),
        )

    def test_format_degree_two_zero_solution(self):
        self.assertEqual(
            format_solution(
                {
                    "type": "degree_two",
                    "discriminant_case": "zero",
                    "x": -1.0,
                }
            ),
            "Discriminant is zero, the solution is:\n-1",
        )

    def test_format_degree_two_negative_solution(self):
        self.assertEqual(
            format_solution(
                {
                    "type": "degree_two",
                    "discriminant_case": "negative",
                    "a": 1.0,
                    "b": 4.0,
                    "abs_discriminant": 12.0,
                    "real_part": -2.0,
                    "imaginary_part": 1.7320508075688772,
                }
            ),
            (
                "Discriminant is strictly negative, the two complex solutions are:\n"
                "\n"
                "real_part = -4 / (2 * 1)\n"
                "real_part = -2\n"
                "\n"
                "imaginary_part = sqrt(12) / abs(2 * 1)\n"
                "imaginary_part = 1.732051\n"
                "\n"
                "x1 = -2 - 1.732051 * i\n"
                "x2 = -2 + 1.732051 * i"
            ),
        )

    def test_negative_discriminant_with_negative_b_formats_negated_value(self):
        output = format_solution(
            {
                "type": "degree_two",
                "discriminant_case": "negative",
                "a": 2.0,
                "b": -4.0,
                "abs_discriminant": 16.0,
                "real_part": 1.0,
                "imaginary_part": 1.0,
            }
        )

        self.assertIn("real_part = 4 / (2 * 2)", output)
        self.assertNotIn("--", output)
        self.assertIn("imaginary_part = sqrt(16) / abs(2 * 2)", output)

    def test_format_unsupported_degree(self):
        self.assertEqual(
            format_solution({"type": "unsupported_degree"}),
            "The polynomial degree is strictly greater than 2, I can't solve.",
        )


if __name__ == "__main__":
    unittest.main()
