from fractions import Fraction
from numbers import Integral
from typing import Optional

from .formatter import format_number, format_solution


def format_solution_with_fraction(result: dict) -> str:
    """Format rational linear solutions as reduced fractions when appropriate."""
    if result.get("type") != "degree_one":
        return format_solution(result)

    a_fraction = _exact_fraction(result.get("a"))
    b_fraction = _exact_fraction(result.get("b"))
    if a_fraction is None or b_fraction is None:
        return format_solution(result)

    solution = -b_fraction / a_fraction
    if solution.denominator == 1:
        return f"The solution is:\nx = {solution.numerator}"

    decimal = format_number(float(solution))
    return f"The solution is:\nx = {solution} ≈ {decimal}"


def _exact_fraction(value) -> Optional[Fraction]:
    """
    Convert values that carry an unambiguous exact rational representation.

    Parsed non-integral floats are deliberately excluded so inputs such as 9.3
    are not turned into surprising large binary-float fractions.
    """
    if isinstance(value, Fraction):
        return value
    if isinstance(value, Integral):
        return Fraction(value)
    if isinstance(value, float) and value.is_integer():
        return Fraction(int(value))
    return None
