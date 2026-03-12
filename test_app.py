"""
test_app.py — Automated Test Cases for CI Pipeline Demo

Uses the pytest framework to validate all functions in app.py.
"""

from app import add, subtract, multiply, reverse_string, capitalize_string


# ── Arithmetic Tests ─────────────────────────────────────────────

class TestAdd:
    def test_add_positive_numbers(self):
        assert add(2, 3) == 5

    def test_add_negative_numbers(self):
        assert add(-1, -1) == -2

    def test_add_zero(self):
        assert add(0, 5) == 5


class TestSubtract:
    def test_subtract_positive(self):
        assert subtract(10, 4) == 6

    def test_subtract_negative_result(self):
        assert subtract(3, 7) == -4


class TestMultiply:
    def test_multiply_positive(self):
        assert multiply(3, 4) == 12

    def test_multiply_by_zero(self):
        assert multiply(5, 0) == 0


# ── String Tests ─────────────────────────────────────────────────

class TestReverseString:
    def test_reverse_word(self):
        assert reverse_string("hello") == "olleh"

    def test_reverse_palindrome(self):
        assert reverse_string("madam") == "madam"

    def test_reverse_empty(self):
        assert reverse_string("") == ""


class TestCapitalizeString:
    def test_capitalize_lower(self):
        assert capitalize_string("jenkins") == "Jenkins"

    def test_capitalize_already(self):
        assert capitalize_string("Python") == "Python"

    def test_capitalize_empty(self):
        assert capitalize_string("") == ""
