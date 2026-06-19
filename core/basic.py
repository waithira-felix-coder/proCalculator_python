import math


class BasicCalculator:

    @staticmethod
    def add(a, b):
        return a + b

    @staticmethod
    def subtract(a, b):
        return a - b

    @staticmethod
    def multiply(a, b):
        return a * b

    @staticmethod
    def divide(a, b):
        if b == 0:
            raise ValueError("Cannot divide by zero")
        return a / b

    @staticmethod
    def square_root(number):
        return math.sqrt(number)

    @staticmethod
    def power(base, exponent):
        return math.pow(base, exponent)

    @staticmethod
    def factorial(number):
        return math.factorial(number)