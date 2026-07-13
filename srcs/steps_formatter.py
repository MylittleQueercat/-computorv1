from .formatter import format_number, format_reduced_form


def format_calculation_steps(
    raw_equation: str,
    left: dict[int, float],
    right: dict[int, float],
    reduced: dict[int, float],
    result: dict,
) -> str:
    """Build optional, human-readable reduction and solving steps."""
    lines = [
        "Calculation steps:",
        f"1. Original equation: {raw_equation.strip()}",
        f"2. Combine like terms: {_format_polynomial(left)} = {_format_polynomial(right)}",
        f"3. Move all terms to the left: {format_reduced_form(reduced)}",
    ]

    result_type = result["type"]
    if result_type == "degree_one":
        lines.extend(_format_degree_one_steps(result))
    elif result_type == "degree_two":
        lines.extend(_format_degree_two_steps(result))
    elif result_type == "identity":
        lines.append("4. The reduced equation is 0 = 0, so every real number works.")
    elif result_type == "no_solution":
        lines.append("4. A non-zero constant cannot equal 0, so there is no solution.")
    else:
        lines.append("4. The reduced degree is greater than 2; solving stops here.")

    return "\n".join(lines)


def _format_degree_one_steps(result: dict) -> list[str]:
    a = format_number(result["a"])
    b = format_number(result["b"])
    opposite_b = format_number(-result["b"])
    solution = format_number(result["solution"])
    return [
        f"4. Isolate the X term: {a} * X^1 = {opposite_b}",
        f"5. Divide both sides by {a}: x = {opposite_b} / {a}",
        f"6. Solve: x = {solution}",
    ]


def _format_degree_two_steps(result: dict) -> list[str]:
    a = format_number(result["a"])
    b = format_number(result["b"])
    c = format_number(result["c"])
    discriminant = format_number(result["discriminant"])
    lines = [
        "4. Compute the discriminant: Δ = b^2 - 4 * a * c",
        f"5. Substitute coefficients: Δ = ({b})^2 - 4 * ({a}) * ({c})",
        f"6. Discriminant: Δ = {discriminant}",
    ]

    case = result["discriminant_case"]
    denominator = format_number(2 * result["a"])
    if case == "positive":
        square_root = format_number(result["sqrt_discriminant"])
        lines.extend(
            [
                f"7. Since Δ > 0, sqrt(Δ) = {square_root}.",
                f"8. x1 = (-({b}) + {square_root}) / ({denominator}) = {format_number(result['x1'])}",
                f"9. x2 = (-({b}) - {square_root}) / ({denominator}) = {format_number(result['x2'])}",
            ]
        )
        return lines

    if case == "zero":
        lines.extend(
            [
                "7. Since Δ = 0, both roots are equal.",
                f"8. x = -({b}) / ({denominator}) = {format_number(result['x'])}",
            ]
        )
        return lines

    square_root = format_number(result["sqrt_abs_discriminant"])
    real_part = format_number(result["real_part"])
    imaginary_part = format_number(result["imaginary_part"])
    lines.extend(
        [
            f"7. Since Δ < 0, sqrt(-Δ) = {square_root}.",
            f"8. Real part: -({b}) / ({denominator}) = {real_part}",
            f"9. Imaginary part: {square_root} / abs({denominator}) = {imaginary_part}",
            f"10. x1 = {real_part} - {imaginary_part} * i",
            f"11. x2 = {real_part} + {imaginary_part} * i",
        ]
    )
    return lines


def _format_polynomial(poly: dict[int, float]) -> str:
    terms: list[str] = []
    for power in sorted(poly):
        coefficient = poly[power]
        if coefficient == 0:
            continue

        term = f"{format_number(abs(coefficient))} * X^{power}"
        if not terms:
            terms.append(f"-{term}" if coefficient < 0 else term)
        elif coefficient < 0:
            terms.append(f" - {term}")
        else:
            terms.append(f" + {term}")

    return "".join(terms) if terms else "0"
