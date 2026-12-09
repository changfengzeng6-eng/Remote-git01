import math
import sys


def calculate(left, operator, right):
    """Return the result of applying the operator to two numbers."""
    if operator == "+":
        return left + right
    if operator == "-":
        return left - right
    if operator == "*":
        return left * right
    if operator == "/":
        return left / right
    raise ValueError("Invalid operator. Use +, -, *, or /.")


def main():
    try:
        left = float(input("First number: "))
        operator = input("Operator (+, -, *, /): ").strip()
        right = float(input("Second number: "))
        if not (math.isfinite(left) and math.isfinite(right)):
            raise ValueError
    except ValueError:
        print("Error: Enter valid, finite numbers.", file=sys.stderr)
        return 1
    except EOFError:
        print("Error: Input ended before the calculation was complete.", file=sys.stderr)
        return 1

    try:
        result = calculate(left, operator, right)
    except ZeroDivisionError:
        print("Error: Cannot divide by zero.", file=sys.stderr)
        return 1
    except ValueError as error:
        print(f"Error: {error}", file=sys.stderr)
        return 1

    print(f"Result: {result}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
