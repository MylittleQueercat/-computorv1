import unittest

from srcs.solver import (
    solve,
    solve_degree_one,
    solve_degree_two,
    sqrt_newton,
)


class SolverTests(unittest.TestCase):
    def test_solve_degree_zero_identity(self):
        self.assertEqual(
            solve({}),
            {
                "type": "identity",
                "degree": 0,
                "solutions": "all_real_numbers",
            },
        )

    def test_solve_degree_zero_no_solution(self):
        self.assertEqual(
            solve({0: 4.0}),
            {
                "type": "no_solution",
                "degree": 0,
                "constant": 4.0,
                "solutions": [],
            },
        )

    def test_solve_degree_one_normal_solution(self):
        result = solve({1: 4.0, 0: 4.0})

        self.assertEqual(result["type"], "degree_one")
        self.assertAlmostEqual(result["solution"], -1.0)

    def test_solve_degree_one_negative_coefficient(self):
        result = solve({1: -2.0, 0: 6.0})

        self.assertEqual(result["a"], -2.0)
        self.assertAlmostEqual(result["solution"], 3.0)

    def test_solve_degree_one_decimal_coefficient(self):
        result = solve({1: 0.5, 0: -2.0})

        self.assertEqual(result["a"], 0.5)
        self.assertAlmostEqual(result["solution"], 4.0)

    def test_solve_degree_one_rejects_zero_a(self):
        with self.assertRaises(ValueError):
            solve_degree_one(0.0, 2.0)

    def test_solve_degree_two_positive_discriminant(self):
        result = solve_degree_two(3.0, 12.0, 4.0)

        self.assertEqual(result["discriminant_case"], "positive")
        self.assertAlmostEqual(result["discriminant"], 96.0)
        self.assertAlmostEqual(result["x1"], -0.3670068381)
        self.assertAlmostEqual(result["x2"], -3.6329931619)

    def test_solve_degree_two_positive_discriminant_with_negative_b(self):
        result = solve_degree_two(3.0, -12.0, 4.0)

        self.assertEqual(result["discriminant_case"], "positive")
        self.assertAlmostEqual(result["discriminant"], 96.0)
        self.assertAlmostEqual(result["x1"], 3.6329931619)
        self.assertAlmostEqual(result["x2"], 0.3670068381)

    def test_solve_degree_two_zero_discriminant(self):
        result = solve({2: 1.0, 1: 2.0, 0: 1.0})

        self.assertEqual(result["discriminant_case"], "zero")
        self.assertEqual(result["discriminant"], 0.0)
        self.assertAlmostEqual(result["x"], -1.0)

    def test_solve_degree_two_negative_discriminant(self):
        result = solve({2: 1.0, 1: 4.0, 0: 7.0})

        self.assertEqual(result["discriminant_case"], "negative")
        self.assertAlmostEqual(result["discriminant"], -12.0)
        self.assertAlmostEqual(result["real_part"], -2.0)
        self.assertAlmostEqual(result["imaginary_part"], 1.7320508075688772)
        self.assertAlmostEqual(result["x1"]["real"], -2.0)
        self.assertAlmostEqual(result["x1"]["imaginary"], -1.7320508075688772)
        self.assertAlmostEqual(result["x2"]["real"], -2.0)
        self.assertAlmostEqual(result["x2"]["imaginary"], 1.7320508075688772)

    def test_solve_degree_two_rejects_zero_a(self):
        with self.assertRaises(ValueError):
            solve_degree_two(0.0, 2.0, 1.0)

    def test_sqrt_newton_zero(self):
        self.assertEqual(sqrt_newton(0), 0.0)

    def test_sqrt_newton_perfect_square(self):
        self.assertAlmostEqual(sqrt_newton(4), 2.0)

    def test_sqrt_newton_non_perfect_square(self):
        self.assertAlmostEqual(sqrt_newton(2), 1.41421356, places=8)

    def test_sqrt_newton_rejects_negative_value(self):
        with self.assertRaises(ValueError):
            sqrt_newton(-1)

    def test_solve_unsupported_degree(self):
        self.assertEqual(
            solve({3: 1.0, 0: 2.0}),
            {
                "type": "unsupported_degree",
                "degree": 3,
                "solutions": [],
            },
        )


if __name__ == "__main__":
    unittest.main()
