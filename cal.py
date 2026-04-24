import re
from typing import Union


class Calculator:
    """A simple calculator that supports basic arithmetic operations."""

    def __init__(self):
        self.history = []

    def add(self, a: Union[int, float], b: Union[int, float]) -> Union[int, float]:
        """Add two numbers."""
        result = a + b
        self.history.append(f"{a} + {b} = {result}")
        return result

    def subtract(self, a: Union[int, float], b: Union[int, float]) -> Union[int, float]:
        """Subtract two numbers."""
        result = a - b
        self.history.append(f"{a} - {b} = {result}")
        return result

    def multiply(self, a: Union[int, float], b: Union[int, float]) -> Union[int, float]:
        """Multiply two numbers."""
        result = a * b
        self.history.append(f"{a} * {b} = {result}")
        return result

    def divide(self, a: Union[int, float], b: Union[int, float]) -> Union[int, float]:
        """Divide two numbers."""
        if b == 0:
            raise ValueError("Cannot divide by zero!")
        result = a / b
        self.history.append(f"{a} / {b} = {result}")
        return result

    def power(self, a: Union[int, float], b: Union[int, float]) -> Union[int, float]:
        """Calculate a to the power of b."""
        result = a ** b
        self.history.append(f"{a} ** {b} = {result}")
        return result

    def modulo(self, a: Union[int, float], b: Union[int, float]) -> Union[int, float]:
        """Calculate modulo (remainder)."""
        if b == 0:
            raise ValueError("Cannot perform modulo by zero!")
        result = a % b
        self.history.append(f"{a} % {b} = {result}")
        return result

    def square_root(self, a: Union[int, float]) -> float:
        """Calculate square root of a number."""
        if a < 0:
            raise ValueError("Cannot calculate square root of negative number!")
        result = a ** 0.5
        self.history.append(f"√{a} = {result}")
        return result

    def get_history(self) -> list:
        """Return calculation history."""
        return self.history

    def clear_history(self):
        """Clear calculation history."""
        self.history = []


def validate_input(value: str) -> Union[int, float]:
    """Validate and convert string input to number."""
    try:
        # Try to convert to integer first
        if '.' not in value:
            return int(value)
        else:
            return float(value)
    except ValueError:
        raise ValueError(f"Invalid input: '{value}' is not a valid number")


def interactive_calculator():
    """Run an interactive calculator session."""
    calc = Calculator()
    print("=" * 50)
    print("         PYTHON CALCULATOR")
    print("=" * 50)
    print("\nOperations available:")
    print("  +  : Addition")
    print("  -  : Subtraction")
    print("  *  : Multiplication")
    print("  /  : Division")
    print("  ** : Power")
    print("  %  : Modulo (Remainder)")
    print("  √  : Square Root (enter 'sqrt' for single number)")
    print("  h  : Show history")
    print("  c  : Clear history")
    print("  q  : Quit")
    print("=" * 50 + "\n")

    while True:
        try:
            user_input = input("\nEnter expression (e.g., '10 + 5') or command: ").strip()

            if not user_input:
                continue

            # Handle special commands
            if user_input.lower() == 'q':
                print("\nGoodbye!")
                break
            elif user_input.lower() == 'h':
                if calc.history:
                    print("\nCalculation History:")
                    for i, entry in enumerate(calc.history, 1):
                        print(f"  {i}. {entry}")
                else:
                    print("\nNo history yet.")
                continue
            elif user_input.lower() == 'c':
                calc.clear_history()
                print("History cleared!")
                continue

            # Handle square root
            if user_input.lower().startswith('sqrt'):
                parts = user_input.split()
                if len(parts) == 2:
                    num = validate_input(parts[1])
                    result = calc.square_root(num)
                    print(f"Result: {result}")
                else:
                    print("Invalid format! Use: sqrt <number>")
                continue

            # Parse and evaluate expression
            # Split by operators while keeping them
            match = re.match(r'^\s*([-+]?\d+\.?\d*)\s*([+\-*/%]{1,2})\s*([-+]?\d+\.?\d*)\s*$', user_input)

            if match:
                num1_str, operator, num2_str = match.groups()
                num1 = validate_input(num1_str)
                num2 = validate_input(num2_str)

                if operator == '+':
                    result = calc.add(num1, num2)
                elif operator == '-':
                    result = calc.subtract(num1, num2)
                elif operator == '*':
                    result = calc.multiply(num1, num2)
                elif operator == '/':
                    result = calc.divide(num1, num2)
                elif operator == '**':
                    result = calc.power(num1, num2)
                elif operator == '%':
                    result = calc.modulo(num1, num2)
                else:
                    print("Unknown operator!")
                    continue

                print(f"Result: {result}")
            else:
                print("Invalid input format! Use: <number> <operator> <number>")
                print("Example: 10 + 5, 20 * 3, 100 / 4")

        except ValueError as e:
            print(f"Error: {e}")
        except KeyboardInterrupt:
            print("\n\nCalculator interrupted. Goodbye!")
            break
        except Exception as e:
            print(f"Unexpected error: {e}")


if __name__ == "__main__":
    interactive_calculator()
