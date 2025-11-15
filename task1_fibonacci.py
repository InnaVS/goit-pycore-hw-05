"""
Task 1: Fibonacci with Caching using Closures
"""


def caching_fibonacci():
    # Create an empty cache dictionary to store calculated Fibonacci numbers
    cache = {}

    def fibonacci(n):
        # Base case: if n is 0 or negative, return 0
        if n <= 0:
            return 0

        # Base case: if n is 1, return 1
        if n == 1:
            return 1

        # Check if the value is already in cache
        if n in cache:
            return cache[n]

        # Calculate the Fibonacci number recursively and store in cache
        cache[n] = fibonacci(n - 1) + fibonacci(n - 2)

        # Return the calculated value
        return cache[n]

    # Return the inner fibonacci function
    return fibonacci


def main():
    # Get the fibonacci function with caching
    fib = caching_fibonacci()

    # Test with example values
    print(f"Fibonacci(10) = {fib(10)}")  # Expected output: 55
    print(f"Fibonacci(15) = {fib(15)}")  # Expected output: 610

    # Additional tests to show caching efficiency
    print(f"Fibonacci(20) = {fib(20)}")  # Expected output: 6765
    print(f"Fibonacci(5) = {fib(5)}")    # Expected output: 5 (uses cached values)


if __name__ == "__main__":
    main()
