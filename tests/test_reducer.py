import unittest

from srcs.reducer import (
    clean_polynomial,
    get_coefficient,
    get_degree,
    reduce_equation,
)


class ReducerTests(unittest.TestCase):
    def test_reduce_equation_combines_like_terms_from_both_sides(self):
        left = {0: 5.0, 1: 4.0, 2: -9.3}
        right = {0: 1.0, 1: 2.0, 2: -3.0}

        self.assertEqual(
            reduce_equation(left, right),
            {0: 4.0, 1: 2.0, 2: -6.300000000000001},
        )

    def test_clean_polynomial_removes_coefficients_close_to_zero(self):
        self.assertEqual(
            clean_polynomial({0: 1e-11, 1: 2.0}),
            {1: 2.0},
        )

    def test_reduce_equation_removes_near_zero_after_subtraction(self):
        left = {0: 1.0}
        right = {0: 1.0 - 1e-11}

        self.assertEqual(reduce_equation(left, right), {})

    def test_reduce_equation_all_terms_cancel_to_empty_polynomial(self):
        left = {0: 5.0, 1: -2.0}
        right = {0: 5.0, 1: -2.0}

        reduced = reduce_equation(left, right)

        self.assertEqual(reduced, {})
        self.assertEqual(get_degree(reduced), 0)

    def test_reduce_equation_keeps_terms_present_only_on_left(self):
        self.assertEqual(
            reduce_equation({2: 3.0}, {}),
            {2: 3.0},
        )

    def test_reduce_equation_negates_terms_present_only_on_right(self):
        self.assertEqual(
            reduce_equation({}, {2: 3.0}),
            {2: -3.0},
        )

    def test_get_degree_returns_zero_for_empty_dict(self):
        self.assertEqual(get_degree({}), 0)

    def test_get_degree_returns_zero_for_all_zero_polynomial(self):
        self.assertEqual(get_degree({0: 0.0, 3: 0.0}), 0)

    def test_get_degree_returns_highest_non_zero_power(self):
        self.assertEqual(get_degree({0: 1.0, 3: 0.0, 2: -5.0}), 2)

    def test_get_degree_ignores_coefficients_within_default_epsilon(self):
        self.assertEqual(get_degree({2: 1e-11, 1: 3.0}), 1)

    def test_get_degree_uses_custom_epsilon(self):
        self.assertEqual(get_degree({2: 1e-7, 1: 3.0}, epsilon=1e-6), 1)

    def test_get_coefficient_returns_existing_coefficient(self):
        self.assertEqual(get_coefficient({2: -5.0}, 2), -5.0)

    def test_get_coefficient_returns_zero_for_missing_power(self):
        self.assertEqual(get_coefficient({2: -5.0}, 1), 0.0)


if __name__ == "__main__":
    unittest.main()
