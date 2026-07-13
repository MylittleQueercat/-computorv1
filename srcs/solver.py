from .reducer import get_coefficient, get_degree


def solve(poly: dict[int, float]) -> dict:
    """Solve a reduced polynomial represented as P(X) = 0."""
    degree = get_degree(poly)

    if degree == 0:
        return solve_degree_zero(get_coefficient(poly, 0))
    if degree == 1:
        return solve_degree_one(
            get_coefficient(poly, 1),
            get_coefficient(poly, 0),
        )
    if degree == 2:
        return solve_degree_two(
            get_coefficient(poly, 2),
            get_coefficient(poly, 1),
            get_coefficient(poly, 0),
        )

    return {
        "type": "unsupported_degree",
        "degree": degree,
        "solutions": [],
    }


def solve_degree_zero(c: float) -> dict:
    """Solve c = 0."""
    if c == 0:
        return {
            "type": "identity",
            "degree": 0,
            "solutions": "all_real_numbers",
        }

    return {
        "type": "no_solution",
        "degree": 0,
        "constant": c,
        "solutions": [],
    }


def solve_degree_one(a: float, b: float) -> dict:
    """Solve aX + b = 0."""
    if a == 0:
        raise ValueError("Coefficient 'a' cannot be zero for degree one")

    return {
        "type": "degree_one",
        "degree": 1,
        "a": a,
        "b": b,
        "formula": "x = -b / a",
        "solution": -b / a,
    }


def solve_degree_two(a: float, b: float, c: float) -> dict:
    """Solve aX^2 + bX + c = 0."""
    if a == 0:
        raise ValueError("Coefficient 'a' cannot be zero for degree two")

    discriminant = b * b - 4 * a * c
    denominator = 2 * a

    if discriminant > 0:
        sqrt_discriminant = sqrt_newton(discriminant)
        x1 = (-b + sqrt_discriminant) / denominator
        x2 = (-b - sqrt_discriminant) / denominator

        return {
            "type": "degree_two",
            "degree": 2,
            "a": a,
            "b": b,
            "c": c,
            "discriminant": discriminant,
            "discriminant_case": "positive",
            "sqrt_discriminant": sqrt_discriminant,
            "x1_formula": "(-b + sqrt(discriminant)) / (2 * a)",
            "x2_formula": "(-b - sqrt(discriminant)) / (2 * a)",
            "x1": x1,
            "x2": x2,
        }

    if discriminant == 0:
        x = -b / denominator

        return {
            "type": "degree_two",
            "degree": 2,
            "a": a,
            "b": b,
            "c": c,
            "discriminant": 0.0,
            "discriminant_case": "zero",
            "x_formula": "-b / (2 * a)",
            "x": x,
        }

    abs_discriminant = -discriminant
    sqrt_abs_discriminant = sqrt_newton(abs_discriminant)
    real_part = -b / denominator
    imaginary_part = sqrt_abs_discriminant / abs(denominator)

    return {
        "type": "degree_two",
        "degree": 2,
        "a": a,
        "b": b,
        "c": c,
        "discriminant": discriminant,
        "discriminant_case": "negative",
        "abs_discriminant": abs_discriminant,
        "sqrt_abs_discriminant": sqrt_abs_discriminant,
        "real_part_formula": "-b / (2 * a)",
        "imaginary_part_formula": "sqrt(-discriminant) / abs(2 * a)",
        "real_part": real_part,
        "imaginary_part": imaginary_part,
        "x1": {
            "real": real_part,
            "imaginary": -imaginary_part,
        },
        "x2": {
            "real": real_part,
            "imaginary": imaginary_part,
        },
    }


def sqrt_newton(value: float, epsilon: float = 1e-12) -> float:
    """Compute the square root of a non-negative number with Newton's method."""
    if value < 0:
        raise ValueError("sqrt_newton only accepts non-negative values")
    if value == 0:
        return 0.0

    guess = value
    if value > 1:
        guess = value / 2

    while True:
        next_guess = (guess + value / guess) / 2
        if abs(next_guess - guess) <= epsilon:
            return next_guess
        guess = next_guess
