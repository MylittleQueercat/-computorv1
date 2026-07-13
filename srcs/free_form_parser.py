import re

from .parser import ParseError, _split_terms


_NUMBER = r"(?:\d+(?:\.\d*)?|\.\d+)(?:[eE][+-]?\d+)?"
_TERM_PATTERN = re.compile(
    rf"^(?P<sign>[+-]?)(?:(?P<number>{_NUMBER})(?:\*)?)?"
    r"(?P<variable>X)?(?:\^(?P<power>.+))?$"
)


def parse_equation_free(raw: str) -> tuple[dict[int, float], dict[int, float]]:
    """Parse an equation using the optional free-form term syntax."""
    if raw is None:
        raise ParseError("Equation is required")

    parts = raw.strip().split("=")
    if len(parts) != 2:
        raise ParseError("Equation must contain exactly one '='")

    left_raw, right_raw = parts[0].strip(), parts[1].strip()
    if not left_raw or not right_raw:
        raise ParseError("Both sides of the equation must be present")

    return parse_side_free(left_raw), parse_side_free(right_raw)


def parse_side_free(side: str) -> dict[int, float]:
    """Parse and combine the free-form terms on one side of an equation."""
    if side is None or not side.strip():
        raise ParseError("Equation side cannot be empty")

    polynomial: dict[int, float] = {}
    for term in _split_terms(side):
        power, coefficient = parse_term_free(term)
        polynomial[power] = polynomial.get(power, 0.0) + coefficient

    return polynomial


def parse_term_free(term: str) -> tuple[int, float]:
    """
    Parse a free-form term and return ``(power, coefficient)``.

    Accepted examples include constants (``4``), bare variables (``X``),
    omitted powers or coefficients, and implicit multiplication (``4X^2``).
    """
    if term is None:
        raise ParseError("Term cannot be empty")

    compact = term.replace(" ", "")
    if not compact:
        raise ParseError("Term cannot be empty")

    invalid_variables = sorted(
        {character for character in compact if character.isalpha()}
        - {"X", "e", "E"}
    )
    if invalid_variables:
        names = ", ".join(f"'{name}'" for name in invalid_variables)
        raise ParseError(
            f"Invalid variable name {names} in term '{term}'; expected 'X'"
        )

    if compact.count("X") > 1:
        raise ParseError(f"Term '{term}' contains more than one variable factor")

    if "^" in compact and "X" not in compact:
        raise ParseError(f"Invalid term '{term}': a power can only follow X")

    if "X^" in compact:
        power_text = compact.split("X^", 1)[1]
        if not power_text:
            raise ParseError(f"Missing power after '^' in term '{term}'")
        if power_text.startswith("-"):
            raise ParseError(
                f"Negative power '{power_text}' in term '{term}' is not supported"
            )
        if re.fullmatch(r"\+?(?:\d+\.\d*|\.\d+)", power_text):
            raise ParseError(
                f"Decimal power '{power_text}' in term '{term}' is not supported; "
                "power must be a non-negative integer"
            )

    if compact.count("*") > 1 or (
        "*" in compact and not re.search(rf"{_NUMBER}\*X", compact)
    ):
        raise ParseError(
            f"Invalid multiplication syntax in term '{term}'; expected coefficient * X"
        )

    match = _TERM_PATTERN.fullmatch(compact)
    if match is None:
        raise ParseError(
            f"Invalid syntax in term '{term}'; expected a number, X, or coefficient * X^power"
        )

    number_raw = match.group("number")
    variable = match.group("variable")
    power_raw = match.group("power")

    if number_raw is None and variable is None:
        raise ParseError(f"Invalid free-form term '{term}'")
    if power_raw is not None and variable is None:
        raise ParseError(f"Invalid free-form term '{term}': power requires X")
    if power_raw is not None and not power_raw.isdigit():
        raise ParseError(f"Invalid power in term '{term}'")

    sign = -1.0 if match.group("sign") == "-" else 1.0
    coefficient = float(number_raw) if number_raw is not None else 1.0
    power = int(power_raw) if power_raw is not None else (1 if variable else 0)

    return power, sign * coefficient
