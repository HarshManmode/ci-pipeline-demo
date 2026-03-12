"""
app.py — Simple Python Application for CI Pipeline Demo

Contains basic utility functions used to demonstrate
automated testing with pytest and Jenkins CI.
"""


def add(a, b):
    """Return the sum of two numbers."""
    return a + b


def subtract(a, b):
    """Return the difference of two numbers."""
    return a - b


def multiply(a, b):
    """Return the product of two numbers."""
    return a * b


def reverse_string(s):
    """Return the reversed version of a string."""
    return s[::-1]


def capitalize_string(s):
    """Return the string with the first letter capitalized."""
    return s.capitalize()
