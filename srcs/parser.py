class ParseError(ValueError):
    """Raised when an equation cannot be parsed."""


def parse_equation(raw: str) -> tuple[dict[int, float], dict[int, float]]:
    """
    Parse a full equation into left and right polynomials.

    Example:
        "5 * X^0 + 4 * X^1 = 1 * X^0"
        -> ({0: 5.0, 1: 4.0}, {0: 1.0})
    """
    if raw is None:
        raise ParseError("Equation is required")

    parts = raw.strip().split("=")
    if len(parts) != 2:
        raise ParseError("Equation must contain exactly one '='")

    left_raw, right_raw = parts[0].strip(), parts[1].strip()
    if not left_raw or not right_raw:
        raise ParseError("Both sides of the equation must be present")

    return parse_side(left_raw), parse_side(right_raw)


def parse_side(side: str) -> dict[int, float]:
    """
    Parse one side of an equation into a polynomial.

    Terms must have the form:
        coefficient * X^power

    The leading '+' sign is optional. A '-' sign may prefix any term.
    """
    if side is None or not side.strip():
        raise ParseError("Equation side cannot be empty")

    terms = _split_terms(side)
    poly: dict[int, float] = {}

    for term in terms:
        power, coefficient = parse_term(term)
        poly[power] = poly.get(power, 0.0) + coefficient

    return poly


def parse_term(term: str) -> tuple[int, float]:
    """
    Parse a single term.

    Input:
        "4 * X^1", "-9.3 * X^2", "+1 * X^0"

    Output:
        (power, coefficient)
    """
    if term is None:
        raise ParseError("Term cannot be empty")

    compact = term.replace(" ", "")
    if not compact:
        raise ParseError("Term cannot be empty")

    if "*" not in compact:
        raise ParseError(f"Invalid term '{term}': missing '*'")

    pieces = compact.split("*")
    if len(pieces) != 2:
        raise ParseError(f"Invalid term '{term}': expected one '*'")

    coefficient_raw, variable_raw = pieces[0], pieces[1]
    if coefficient_raw in ("", "+", "-"):
        raise ParseError(f"Invalid coefficient in term '{term}'")

    if not variable_raw.startswith("X^"):
        raise ParseError(f"Invalid variable part in term '{term}'")

    power_raw = variable_raw[2:]
    if not power_raw:
        raise ParseError(f"Invalid power in term '{term}'")

    try:
        coefficient = float(coefficient_raw)
    except ValueError as exc:
        raise ParseError(f"Invalid coefficient in term '{term}'") from exc

    if not _is_non_negative_integer(power_raw):
        raise ParseError(f"Invalid power in term '{term}'")

    return int(power_raw), coefficient


def _split_terms(side: str) -> list[str]:
    terms: list[str] = []
    start = 0
    compact = side.strip()

    for index, char in enumerate(compact):
        if index > 0 and char in "+-":
            previous = compact[index - 1]
            if previous not in ("^", "e", "E"):
                terms.append(compact[start:index].strip())
                start = index

    terms.append(compact[start:].strip())

    if any(term == "" for term in terms):
        raise ParseError(f"Invalid expression '{side}'")

    return terms


def _is_non_negative_integer(value: str) -> bool:
    return value.isdigit()
