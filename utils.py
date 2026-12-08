"""Reusable functions for the Python Module Toolkit."""

def add(a, b):
    """Return the sum of two numbers."""
    return a + b

def subtract(a, b):
    """Return the difference of two numbers."""
    return a - b

def multiply(a, b):
    """Return the product of two numbers."""
    return a * b

def divide(a, b):
    """Divide a by b, with a helpful zero-division error."""
    if b == 0:
        raise ZeroDivisionError("Cannot divide by zero.")
    return a / b

def factorial(number):
    """Return the factorial of a non-negative integer."""
    if number < 0:
        raise ValueError("Factorial is not defined for negative numbers.")
    if number > 1000:
        raise ValueError("Please enter a number less than or equal to 1000.")
    answer = 1
    for value in range(2, number + 1):
        answer *= value
    return answer

def reverse_text(text):
    """Return text in reverse order."""
    return text[::-1]

def count_vowels(text):
    """Count vowels in a text string."""
    return sum(1 for char in text.lower() if char in "aeiou")

def is_palindrome(text):
    """Check whether text reads the same forward and backward."""
    cleaned = "".join(char.lower() for char in text if char.isalnum())
    return cleaned == cleaned[::-1]
