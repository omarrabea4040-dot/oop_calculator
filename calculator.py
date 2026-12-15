"""Calculator engine. It has no GUI dependencies."""
from __future__ import annotations

import math

from operations import Add, Divide, Multiply, Operation, Subtract


class Calculator:
    """Hold the calculator state and apply operations from left to right."""

    MAX_DIGITS = 15

    def __init__(self) -> None:
        self._operations: dict[str, Operation] = {
            "+": Add(),
            "-": Subtract(),
            "*": Multiply(),
            "/": Divide(),
        }
        self.clear()

    @property
    def display(self) -> str:
        """Text for the main display line."""
        if self._error:
            return self._error
        if self._typing or self._current_value is None:
            return self._entry
        return self._format(self._current_value)

    @property
    def expression(self) -> str:
        """Text for the running expression line."""
        return " ".join(self._tokens)

    @property
    def has_error(self) -> bool:
        return self._error is not None

    def press(self, key: str) -> None:
        """Handle one key: 0-9 . + - * / = C ⌫ (raise ValueError otherwise)."""
        if len(key) == 1 and key in "0123456789":
            self.input_digit(key)
        elif key == ".":
            self.input_decimal()
        elif key in self._operations:
            self.set_operator(key)
        elif key == "=":
            self.equals()
        elif key == "C":
            self.clear()
        elif key == "⌫":
            self.backspace()
        else:
            raise ValueError(f"Invalid input: {key!r}")

    def clear(self) -> None:
        """Reset everything."""
        self._entry = "0"
        self._current_value: float | None = None
        self._pending_operation: Operation | None = None
        self._tokens: list[str] = []
        self._typing = False    # True while a number is being typed
        self._finished = False  # True right after "="
        self._error: str | None = None

    def input_digit(self, digit: str) -> None:
        """Append one digit to the number being typed."""
        if len(digit) != 1 or digit not in "0123456789":
            raise ValueError(f"Invalid digit: {digit!r}")
        self._start_entry()
        if self._entry == "0":
            self._entry = digit
        elif len(self._entry.replace(".", "")) < self.MAX_DIGITS:
            self._entry += digit

    def input_decimal(self) -> None:
        """Add a decimal point, at most one per number."""
        self._start_entry()
        if "." not in self._entry:
            self._entry += "."

    def backspace(self) -> None:
        """Delete the last typed character. Results cannot be edited."""
        if self._error:
            self.clear()
        elif self._typing:
            self._entry = self._entry[:-1] or "0"

    def set_operator(self, symbol: str) -> None:
        """Choose an operator, first solving any pending operation."""
        if symbol not in self._operations:
            raise ValueError(f"Invalid operator: {symbol!r}")
        if self._error:
            return
        operation = self._operations[symbol]
        if self._finished:
            # Continue calculating from the previous result.
            self._tokens = [self.display]
            self._finished = False
        elif self._pending_operation and not self._typing:
            # Consecutive operators: the latest one replaces the earlier one.
            self._tokens[-1] = operation.symbol
            self._pending_operation = operation
            return
        else:
            value = float(self._entry)
            self._tokens.append(self._format(value))
            if self._pending_operation:
                self._apply(value)
                if self._error:
                    return
            else:
                self._current_value = value
        self._tokens.append(operation.symbol)
        self._pending_operation = operation
        self._typing = False

    def equals(self) -> None:
        """Solve the pending operation. "5 + =" reuses 5 as the operand."""
        if self._error or self._pending_operation is None:
            return
        value = float(self._entry) if self._typing else self._current_value
        self._tokens += [self._format(value), "="]
        self._apply(value)
        if not self._error:
            self._pending_operation = None
            self._typing = False
            self._finished = True

    def _start_entry(self) -> None:
        if self._error or self._finished:
            self.clear()
        if not self._typing:
            self._entry = "0"
            self._typing = True

    def _apply(self, operand: float) -> None:
        try:
            result = self._pending_operation.execute(self._current_value, operand)
            if not math.isfinite(result):
                raise OverflowError
        except ZeroDivisionError:
            self._error = "Cannot divide by zero"
        except OverflowError:
            self._error = "Result too large"
        else:
            self._current_value = result

    @staticmethod
    def _format(value: float) -> str:
        return "0" if value == 0 else f"{value:.15g}"
