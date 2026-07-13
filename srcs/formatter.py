def format_reduced_form(poly: dict[int, float]) -> str:
    """Format a reduced polynomial as P(X) = 0."""
    terms: list[str] = []

    for power in sorted(poly):
        coefficient = poly[power]
        if coefficient == 0:
            continue

        number = format_number(abs(coefficient))
        term = f"{number} * X^{power}"

        if not terms:
            if coefficient < 0:
                terms.append(f"-{term}")
            else:
                terms.append(term)
        elif coefficient < 0:
            terms.append(f" - {term}")
        else:
            terms.append(f" + {term}")

    if not terms:
        return "0 = 0"

    return f"{''.join(terms)} = 0"


def format_degree(degree: int) -> str:
    return f"Polynomial degree: {degree}"


def format_solution(result: dict) -> str:
    result_type = result["type"]

    if result_type == "identity":
        return "All real numbers are solutions."

    if result_type == "no_solution":
        return "There is no solution."

    if result_type == "degree_one":
        return f"The solution is:\n{format_number(result['solution'])}"

    if result_type == "degree_two":
        return _format_degree_two_solution(result)

    if result_type == "unsupported_degree":
        return "The polynomial degree is strictly greater than 2, I can't solve."

    raise ValueError(f"Unknown solution type: {result_type}")


def format_number(value: float) -> str:
    """Format a number with at most 6 decimals and no scientific notation."""
    rounded = round(value, 6)
    if rounded == 0:
        rounded = 0.0

    return f"{rounded:.6f}".rstrip("0").rstrip(".")


def _format_degree_two_solution(result: dict) -> str:
    discriminant_case = result["discriminant_case"]

    if discriminant_case == "positive":
        return "\n".join(
            [
                "Discriminant is strictly positive, the two solutions are:",
                format_number(result["x1"]),
                format_number(result["x2"]),
            ]
        )

    if discriminant_case == "zero":
        return "\n".join(
            [
                "Discriminant is zero, the solution is:",
                format_number(result["x"]),
            ]
        )

    if discriminant_case == "negative":
        real_part = format_number(result["real_part"])
        imaginary_part = format_number(result["imaginary_part"])
        negative_b = format_number(-result["b"])

        return "\n".join(
            [
                "Discriminant is strictly negative, the two complex solutions are:",
                "",
                f"real_part = {negative_b} / (2 * {format_number(result['a'])})",
                f"real_part = {real_part}",
                "",
                (
                    "imaginary_part = "
                    f"sqrt({format_number(result['abs_discriminant'])}) / "
                    f"abs(2 * {format_number(result['a'])})"
                ),
                f"imaginary_part = {imaginary_part}",
                "",
                f"x1 = {real_part} - {imaginary_part} * i",
                f"x2 = {real_part} + {imaginary_part} * i",
            ]
        )

    raise ValueError(f"Unknown discriminant case: {discriminant_case}")
