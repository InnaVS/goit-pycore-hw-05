"""
Task 2: Number Generator and Profit Calculator
"""

import re
from typing import Callable, Generator


def generator_numbers(text: str) -> Generator[float, None, None]:
    # Regular expression pattern to match real numbers
    # \b ensures word boundaries (spaces on both sides)
    # \d+ matches one or more digits
    # \.?\d* matches an optional decimal point followed by optional digits
    pattern = r'\b\d+\.\d+\b'

    # Find all matches in the text
    matches = re.findall(pattern, text)

    # Yield each number as a float
    for match in matches:
        yield float(match)


def sum_profit(text: str, func: Callable[[str], Generator[float, None, None]]) -> float:
    # Use the generator function to get all numbers and sum them
    total = sum(func(text))

    return total


def main():
    # Example text with income information
    text = ("Загальний дохід працівника складається з декількох частин: "
            "1000.01 як основний дохід, доповнений додатковими надходженнями "
            "27.45 і 324.00 доларів.")

    # Calculate total income
    total_income = sum_profit(text, generator_numbers)

    # Display the result
    print(f"Загальний дохід: {total_income}")

    # Additional demonstration: show individual numbers
    print("\nЧисла знайдені в тексті:")
    for number in generator_numbers(text):
        print(f"  {number}")


if __name__ == "__main__":
    main()
