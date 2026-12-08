"""A beginner-friendly command-line calculator."""

from __future__ import annotations

import math


def _is_finite_number(value: float) -> bool:
    """Return False for values too large to convert to a finite float."""
    try:
        return math.isfinite(value)
    except OverflowError:
        return False


def calculate(first: float, operator: str, second: float) -> float:
    """Perform a supported arithmetic operation on two finite numbers.

    Supported operators: +, -, *, /, //, %, and **.
    """
    if not _is_finite_number(first) or not _is_finite_number(second):
        raise ValueError("Please use finite numbers.")

    operations = {
        "+": lambda: first + second,
        "-": lambda: first - second,
        "*": lambda: first * second,
        "/": lambda: first / second,
        "//": lambda: first // second,
        "%": lambda: first % second,
        "**": lambda: first**second,
    }

    if operator not in operations:
        raise ValueError(
            f"Unsupported operator: {operator}. "
            "Choose +, -, *, /, //, %, or **."
        )

    try:
        result = operations[operator]()
    except OverflowError as error:
        raise ValueError("That calculation is too large.") from error

    # A negative number raised to a fractional power can produce a complex
    # result. This beginner calculator intentionally supports real numbers only.
    if isinstance(result, complex) or not _is_finite_number(result):
        raise ValueError("The result is outside the supported real-number range.")

    return result


def read_number(prompt: str) -> float:
    """Prompt until the user enters a valid finite number."""
    value = input(prompt).strip()
    try:
        number = float(value)
    except ValueError as error:
        raise ValueError(f"{value!r} is not a valid number.") from error

    if not _is_finite_number(number):
        raise ValueError("Please enter a finite number, such as 12 or 3.5.")

    return number


def main() -> None:
    """Run the interactive calculator until the user chooses to quit."""
    print("Simple Calculator")
    print("Operations: +  -  *  /  //  %  **")
    print("Enter q when asked for the first number to quit.")

    while True:
        try:
            first_text = input("\nFirst number (or q to quit): ").strip()
            if first_text.lower() == "q":
                print("Goodbye!")
                break

            try:
                first = float(first_text)
            except ValueError as error:
                raise ValueError(f"{first_text!r} is not a valid number.") from error

            if not math.isfinite(first):
                raise ValueError("Please enter a finite first number.")

            operator = input("Operator: ").strip()
            second = read_number("Second number: ")
            result = calculate(first, operator, second)
            print(f"Result: {result:g}")
        except ZeroDivisionError:
            print("Math error: division or modulo by zero is not allowed.")
        except ValueError as error:
            print(f"Input error: {error}")
        except (EOFError, KeyboardInterrupt):
            print("\nGoodbye!")
            break


if __name__ == "__main__":
    main()
