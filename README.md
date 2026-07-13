Computor v1
===========

A small Python command-line program for reducing and solving polynomial
equations of degree 0, 1, or 2. Higher-degree equations are reduced and their
degree is reported, but they are not solved.

Mandatory mode
--------------

With no flags, terms must use the mandatory project format:

```text
a * X^p
```

Example:

```bash
python3 -m srcs.main "5 * X^0 + 4 * X^1 - 9.3 * X^2 = 1 * X^0"
```

Standard input is also supported:

```bash
echo "5 * X^0 + 4 * X^1 = 1 * X^0" | python3 -m srcs.main
```

All bonus behavior is opt-in. Running the program without flags continues to
use `parser.py` and preserves the mandatory output format.

Commands use Python's package runner (`python3 -m srcs.main`) from the project
root. This is preferred over executing `srcs/main.py` directly because it
creates a reliable package context for the relative imports inside `srcs`.

Bonus flags
-----------

### `--free`

Use the free-form parser. It accepts constants, omitted coefficients or powers,
and implicit multiplication:

```text
4          -> 4 * X^0
X          -> 1 * X^1
4 * X      -> 4 * X^1
X^6        -> 1 * X^6
4X, 4X^2   -> 4 * X^1, 4 * X^2
```

Powers may be unordered or repeated; like terms are combined automatically.
The strict `a * X^p` form remains valid in this mode.

```bash
python3 -m srcs.main --free "5 + 4 * X + X^2 = X^2"
python3 -m srcs.main --free "X^2 + 5 + X^2 = 4X + 1"
```

Free mode also reports targeted syntax errors for misspelled variables,
negative or decimal powers, missing powers, and malformed multiplication.

### `--fraction`

For a degree-one equation whose reduced coefficients are integers (or exact
`Fraction` values when used through the Python API), display a reduced rational
solution and its decimal approximation:

```bash
python3 -m srcs.main --free --fraction "2 + 14X = 0"
```

```text
x = -1/7 ≈ -0.142857
```

Integer solutions are shown as integers. Non-integral floating coefficients
such as `9.3` retain the normal decimal output instead of being forced into a
binary-float fraction.

### `--steps`

Show intermediate calculations. Degree-one output includes the original
equation, combination of like terms, moving terms, isolation, division, and the
result. Degree-two output additionally shows the full discriminant substitution
and root calculations for positive, zero, and negative discriminants.

```bash
python3 -m srcs.main --free --steps "X^2 - 3X + 2 = 0"
```

Flags can be combined and may appear before or after each other:

```bash
python3 -m srcs.main --steps --fraction --free "2 + 14X = 0"
```

Modules
-------

- `srcs/parser.py`: strict mandatory parser; unchanged by free-form parsing.
- `srcs/free_form_parser.py`: opt-in free-form parser and targeted syntax errors.
- `srcs/reducer.py`: moves all terms to the left, combines terms, and computes degree.
- `srcs/solver.py`: solves degree 0, 1, and 2 equations, using Newton's method for square roots.
- `srcs/formatter.py`: mandatory reduced-form, degree, number, and solution formatting.
- `srcs/fraction_formatter.py`: optional reduced-fraction formatting for rational linear solutions.
- `srcs/steps_formatter.py`: optional intermediate reduction and solving steps.
- `srcs/main.py`: command-line entry point and flag orchestration.
- `tests/`: the complete mandatory and bonus regression suite.

Tests
-----

Run the complete suite with:

```bash
python3 -m unittest discover -s tests -v
```
