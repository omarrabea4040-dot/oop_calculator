"""Arithmetic operations: an abstract interface and four concrete classes."""
from __future__ import annotations

from abc import ABC, abstractmethod


class Operation(ABC):
    """Common interface for every binary arithmetic operation."""

    symbol: str = ""

    @abstractmethod
    def execute(self, a: float, b: float) -> float:
        """Return the result of applying this operation to a and b."""


class Add(Operation):
    """Addition."""

    symbol = "+"

    def execute(self, a: float, b: float) -> float:
        return a + b


class Subtract(Operation):
    """Subtraction."""

    symbol = "−"

    def execute(self, a: float, b: float) -> float:
        return a - b


class Multiply(Operation):
    """Multiplication."""

    symbol = "×"

    def execute(self, a: float, b: float) -> float:
        return a * b


class Divide(Operation):
    """Division."""

    symbol = "÷"

    def execute(self, a: float, b: float) -> float:
        if b == 0:
            raise ZeroDivisionError("Cannot divide by zero")
        return a / b
