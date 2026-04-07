def fibonacci(n):
    """Compute the nth Fibonacci number (0-indexed)."""
    if n <= 0:
        return 0
    elif n == 1:
        return 1
    else:
        a, b = 0, 1
        for _ in range(2, n + 1):
            a, b = b, a + b
        return b
    
number = input("Enter a non-negative integer: ")

print(f"The {number}th Fibonacci number is: {fibonacci(int(number))}")