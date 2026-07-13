import unittest

from srcs.solver import solve
from srcs.steps_formatter import format_calculation_steps


class StepsFormatterTests(unittest.TestCase):
    def format_steps(self, raw, left, right, reduced):
        return format_calculation_steps(raw, left, right, reduced, solve(reduced))

    def test_degree_one_shows_reduction_and_isolation(self):
        output = self.format_steps(
            "5 + 4X = 0",
            {0: 5.0, 1: 4.0},
            {0: 0.0},
            {0: 5.0, 1: 4.0},
        )
        self.assertIn("1. Original equation: 5 + 4X = 0", output)
        self.assertIn("2. Combine like terms: 5 * X^0 + 4 * X^1 = 0", output)
        self.assertIn("3. Move all terms to the left: 5 * X^0 + 4 * X^1 = 0", output)
        self.assertIn("4. Isolate the X term: 4 * X^1 = -5", output)
        self.assertIn("5. Divide both sides by 4: x = -5 / 4", output)
        self.assertIn("6. Solve: x = -1.25", output)

    def test_positive_discriminant_shows_formula_substitution_and_both_roots(self):
        output = self.format_steps(
            "X^2 - 3X + 2 = 0",
            {2: 1.0, 1: -3.0, 0: 2.0},
            {0: 0.0},
            {2: 1.0, 1: -3.0, 0: 2.0},
        )
        self.assertIn("Δ = b^2 - 4 * a * c", output)
        self.assertIn("Δ = (-3)^2 - 4 * (1) * (2)", output)
        self.assertIn("Discriminant: Δ = 1", output)
        self.assertIn("x1 = (-(-3) + 1) / (2) = 2", output)
        self.assertIn("x2 = (-(-3) - 1) / (2) = 1", output)

    def test_zero_discriminant_shows_equal_root_substitution(self):
        output = self.format_steps(
            "X^2 + 2X + 1 = 0",
            {2: 1.0, 1: 2.0, 0: 1.0},
            {0: 0.0},
            {2: 1.0, 1: 2.0, 0: 1.0},
        )
        self.assertIn("Discriminant: Δ = 0", output)
        self.assertIn("Since Δ = 0, both roots are equal", output)
        self.assertIn("x = -(2) / (2) = -1", output)

    def test_negative_discriminant_shows_complex_parts_and_roots(self):
        output = self.format_steps(
            "X^2 + 4X + 7 = 0",
            {2: 1.0, 1: 4.0, 0: 7.0},
            {0: 0.0},
            {2: 1.0, 1: 4.0, 0: 7.0},
        )
        self.assertIn("Discriminant: Δ = -12", output)
        self.assertIn("Since Δ < 0, sqrt(-Δ) = 3.464102", output)
        self.assertIn("Real part: -(4) / (2) = -2", output)
        self.assertIn("Imaginary part: 3.464102 / abs(2) = 1.732051", output)
        self.assertIn("x1 = -2 - 1.732051 * i", output)
        self.assertIn("x2 = -2 + 1.732051 * i", output)

    def test_degree_zero_identity_explains_result(self):
        output = self.format_steps("X = X", {1: 1.0}, {1: 1.0}, {})
        self.assertIn("reduced equation is 0 = 0", output)


if __name__ == "__main__":
    unittest.main()
