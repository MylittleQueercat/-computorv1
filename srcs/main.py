import sys

from .formatter import format_degree, format_reduced_form, format_solution
from .fraction_formatter import format_solution_with_fraction
from .free_form_parser import parse_equation_free
from .parser import ParseError, parse_equation
from .reducer import get_degree, reduce_equation
from .solver import solve
from .steps_formatter import format_calculation_steps


def main() -> int:
    arguments = sys.argv[1:]
    free_mode = "--free" in arguments
    fraction_mode = "--fraction" in arguments
    steps_mode = "--steps" in arguments
    arguments = [
        argument
        for argument in arguments
        if argument not in ("--free", "--fraction", "--steps")
    ]

    if len(arguments) > 1:
        print("Error: expected a single equation", file=sys.stderr)
        return 1

    if arguments:
        raw_equation = arguments[0]
    else:
        raw_equation = sys.stdin.readline()

    try:
        equation_parser = parse_equation_free if free_mode else parse_equation
        left, right = equation_parser(raw_equation)
        reduced = reduce_equation(left, right)
        degree = get_degree(reduced)
        result = solve(reduced)

        print(f"Reduced form: {format_reduced_form(reduced)}")
        print(format_degree(degree))
        if steps_mode:
            print(
                format_calculation_steps(
                    raw_equation,
                    left,
                    right,
                    reduced,
                    result,
                )
            )
        solution_formatter = (
            format_solution_with_fraction if fraction_mode else format_solution
        )
        print(solution_formatter(result))
    except (ParseError, ValueError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
