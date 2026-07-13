def reduce_equation(
    left: dict[int, float],
    right: dict[int, float],
    epsilon: float = 1e-10,
) -> dict[int, float]:
    """
    Reduce left = right into left - right = 0.

    Terms whose absolute coefficient is less than or equal to epsilon are
    removed by clean_polynomial.
    """
    reduced: dict[int, float] = {}

    for power, coefficient in left.items():
        reduced[power] = reduced.get(power, 0.0) + coefficient

    for power, coefficient in right.items():
        reduced[power] = reduced.get(power, 0.0) - coefficient

    return clean_polynomial(reduced, epsilon)


def clean_polynomial(
    poly: dict[int, float],
    epsilon: float = 1e-10,
) -> dict[int, float]:
    """
    Remove terms with coefficients close enough to zero.

    The zero polynomial is represented as an empty dict.
    """
    cleaned: dict[int, float] = {}

    for power, coefficient in poly.items():
        if abs(coefficient) > epsilon:
            cleaned[power] = coefficient

    return cleaned


def get_degree(poly: dict[int, float], epsilon: float = 1e-10) -> int:
    """
    Return the highest non-zero power.

    Empty polynomials and all-zero polynomials have degree 0.
    """
    non_zero_powers = [
        power
        for power, coefficient in poly.items()
        if abs(coefficient) > epsilon
    ]

    if not non_zero_powers:
        return 0

    return max(non_zero_powers)


def get_coefficient(poly: dict[int, float], power: int) -> float:
    """Return the coefficient for a power, or 0.0 when absent."""
    return poly.get(power, 0.0)
