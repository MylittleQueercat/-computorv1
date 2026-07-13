import subprocess
import sys
import unittest


class MainCliTests(unittest.TestCase):
    MAIN_COMMAND = [sys.executable, "-m", "srcs.main"]

    def run_main_with_arg(self, equation: str) -> subprocess.CompletedProcess:
        return subprocess.run(
            [*self.MAIN_COMMAND, equation],
            capture_output=True,
            text=True,
            check=False,
        )

    def run_main_with_stdin(self, equation: str) -> subprocess.CompletedProcess:
        return subprocess.run(
            self.MAIN_COMMAND,
            input=f"{equation}\n",
            capture_output=True,
            text=True,
            check=False,
        )

    def run_main_free(self, equation: str) -> subprocess.CompletedProcess:
        return subprocess.run(
            [*self.MAIN_COMMAND, "--free", equation],
            capture_output=True,
            text=True,
            check=False,
        )

    def test_cli_argument_mode_with_official_example(self):
        result = self.run_main_with_arg(
            "5 * X^0 + 4 * X^1 - 9.3 * X^2 = 1 * X^0"
        )

        self.assertEqual(result.returncode, 0)
        self.assertEqual(result.stderr, "")
        self.assertIn(
            "Reduced form: 4 * X^0 + 4 * X^1 - 9.3 * X^2 = 0",
            result.stdout,
        )
        self.assertIn("Polynomial degree: 2", result.stdout)
        self.assertIn(
            "Discriminant is strictly positive, the two solutions are:",
            result.stdout,
        )
        self.assertIn("-0.475131", result.stdout)
        self.assertIn("0.905239", result.stdout)

    def test_stdin_mode(self):
        result = self.run_main_with_stdin("5 * X^0 + 4 * X^1 = 4 * X^0")

        self.assertEqual(result.returncode, 0)
        self.assertEqual(result.stderr, "")
        self.assertIn(
            "Reduced form: 1 * X^0 + 4 * X^1 = 0",
            result.stdout,
        )
        self.assertIn("Polynomial degree: 1", result.stdout)
        self.assertIn("The solution is:\n-0.25", result.stdout)

    def test_error_input_writes_stderr_and_exits_non_zero(self):
        result = self.run_main_with_arg("5 * X^0 =")

        self.assertNotEqual(result.returncode, 0)
        self.assertEqual(result.stdout, "")
        self.assertIn("Error:", result.stderr)
        self.assertIn("Both sides of the equation must be present", result.stderr)

    def test_degree_zero_identity(self):
        result = self.run_main_with_arg("5 * X^0 = 5 * X^0")

        self.assertEqual(result.returncode, 0)
        self.assertIn("Reduced form: 0 = 0", result.stdout)
        self.assertIn("Polynomial degree: 0", result.stdout)
        self.assertIn("All real numbers are solutions.", result.stdout)

    def test_degree_three_unsupported(self):
        result = self.run_main_with_arg(
            "8 * X^0 - 6 * X^1 + 0 * X^2 - 5.6 * X^3 = 3 * X^0"
        )

        self.assertEqual(result.returncode, 0)
        self.assertIn(
            "Reduced form: 5 * X^0 - 6 * X^1 - 5.6 * X^3 = 0",
            result.stdout,
        )
        self.assertIn("Polynomial degree: 3", result.stdout)
        self.assertIn(
            "The polynomial degree is strictly greater than 2, I can't solve.",
            result.stdout,
        )

    def test_free_flag_accepts_official_bonus_example(self):
        result = self.run_main_free("5 + 4 * X + X^2 = X^2")

        self.assertEqual(result.returncode, 0)
        self.assertEqual(result.stderr, "")
        self.assertIn("Reduced form: 5 * X^0 + 4 * X^1 = 0", result.stdout)
        self.assertIn("The solution is:\n-1.25", result.stdout)

    def test_free_syntax_stays_disabled_without_flag(self):
        result = self.run_main_with_arg("5 + 4 * X + X^2 = X^2")

        self.assertNotEqual(result.returncode, 0)
        self.assertIn("Error:", result.stderr)

    def test_fraction_flag_formats_reduced_rational_solution(self):
        result = subprocess.run(
            [
                *self.MAIN_COMMAND,
                "--free",
                "--fraction",
                "2 + 14X = 0",
            ],
            capture_output=True,
            text=True,
            check=False,
        )

        self.assertEqual(result.returncode, 0)
        self.assertIn("x = -1/7 ≈ -0.142857", result.stdout)

    def test_steps_flag_adds_linear_calculation_steps(self):
        result = subprocess.run(
            [*self.MAIN_COMMAND, "--free", "--steps", "5 + 4X = 0"],
            capture_output=True,
            text=True,
            check=False,
        )

        self.assertEqual(result.returncode, 0)
        self.assertIn("Calculation steps:", result.stdout)
        self.assertIn("4. Isolate the X term: 4 * X^1 = -5", result.stdout)
        self.assertIn("6. Solve: x = -1.25", result.stdout)

    def test_steps_are_not_printed_without_flag(self):
        result = self.run_main_with_arg("5 * X^0 + 4 * X^1 = 0 * X^0")

        self.assertEqual(result.returncode, 0)
        self.assertNotIn("Calculation steps:", result.stdout)


if __name__ == "__main__":
    unittest.main()
