#!/usr/bin/env python3
"""
Simple Command-Line Calculator
Author: Keerti Chougala
Description: A robust CLI calculator supporting basic arithmetic operations.
"""

from typing import Callable, Tuple


# ---------- Arithmetic Operations ----------

def add(x: float, y: float) -> float:
    """Add two numbers."""
    return x + y


def subtract(x: float, y: float) -> float:
    """Subtract two numbers."""
    return x - y


def multiply(x: float, y: float) -> float:
    """Multiply two numbers."""
    return x * y


def divide(x: float, y: float) -> float:
    """Divide two numbers."""
    if y == 0:
        raise ValueError("Cannot divide by zero!")
    return x / y


# Centralized operation mapping (clean & extensible)
OPERATIONS: dict[str, Callable[[float, float], float]] = {
    '+': add,
    '-': subtract,
    '*': multiply,
    '/': divide
}


# ---------- Utility Functions ----------

def get_number(prompt: str) -> float:
    """Get a valid number input from the user."""
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("❌ Invalid input! Please enter a valid number.")


def get_operation() -> Tuple[str, Callable[[float, float], float]]:
    """Get a valid arithmetic operation from the user."""
    while True:
        operation = input("\nEnter operation (+, -, *, /): ").strip()
        if operation in OPERATIONS:
            return operation, OPERATIONS[operation]
        print("❌ Invalid operation! Please choose from +, -, *, /")


def format_result(result: float) -> float | int:
    """Format result to remove unnecessary decimal places."""
    if result.is_integer():
        return int(result)
    return round(result, 10)


def display_welcome() -> None:
    """Display welcome message."""
    print("\n" + "=" * 50)
    print("     WELCOME TO COMMAND-LINE CALCULATOR")
    print("=" * 50)
    print("Supported operations:")
    print("  +  Addition")
    print("  -  Subtraction")
    print("  *  Multiplication")
    print("  /  Division")
    print("=" * 50 + "\n")


# ---------- Main Program ----------

def main() -> None:
    """Main calculator execution loop."""
    display_welcome()

    while True:
        try:
            num1 = get_number("Enter first number: ")
            op_symbol, operation = get_operation()
            num2 = get_number("Enter second number: ")

            result = operation(num1, num2)
            result = format_result(result)

            print(f"\n✓ Result: {num1} {op_symbol} {num2} = {result}\n")

        except ValueError as error:
            print(f"❌ Error: {error}\n")
        except Exception as error:
            print(f"❌ Unexpected error: {error}\n")

        continue_calc = input("Perform another calculation? (yes/no): ").strip().lower()
        if not continue_calc.startswith('y'):
            print("\n" + "=" * 50)
            print("Thank you for using Calculator! Goodbye! 👋")
            print("=" * 50 + "\n")
            break


if __name__ == "__main__":
    main()

