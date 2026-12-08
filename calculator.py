"""A small, beginner-friendly command-line calculator."""

from __future__ import annotations


def calculate(first: float, operator: str, second: float) -> float:
    """Perform one of the four basic arithmetic operations."""
    operations = {
        "+": lambda: first + second,
        "-": lambda: first - second,
        "*": lambda: first * second,
        "/": lambda: first / second,
    }

    if operator not in operations:
        raise ValueError(f"Unsupported operator: {operator}")

    if operator == "/" and second == 0:
        raise ZeroDivisionError("You cannot divide by zero.")

    return operations[operator]()


def main() -> None:
    """Read a calculation from the user and display the result."""
    print("Simple Calculator")
    print("Use +, -, *, or /. Type q at the operator prompt to quit.")

    while True:
        try:
            first_text = input("\nFirst number: ").strip()
            first = float(first_text)

            operator = input("Operator (+, -, *, /): ").strip()
            if operator.lower() == "q":
                print("Goodbye!")
                break

            second = float(input("Second number: ").strip())
            result = calculate(first, operator, second)
            print(f"Result: {result:g}")
        except ValueError as error:
            print(f"Input error: {error}")
        except ZeroDivisionError as error:
            print(f"Math error: {error}")


if __name__ == "__main__":
    main()
