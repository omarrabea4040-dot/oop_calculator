"""Tkinter interface. All arithmetic is delegated to the Calculator class."""
from __future__ import annotations

import tkinter as tk
from tkinter import font as tkfont

from calculator import Calculator

BACKGROUND = "#1B2130"
TEXT = "#F4F6FB"
MUTED = "#93A0BA"
ERROR = "#FF8A80"
FONT = "Segoe UI"

# style name: (normal colour, hover colour, text colour)
STYLES = {
    "digit": ("#2C354A", "#3A455F", TEXT),
    "operator": ("#3D5A99", "#4C6DB6", TEXT),
    "clear": ("#8E3B46", "#A84955", TEXT),
    "edit": ("#465069", "#57627F", TEXT),
    "equals": ("#F2B134", "#FFC457", BACKGROUND),
}

# (label, key sent to the engine, style, row, column, column span)
BUTTONS = [
    ("C", "C", "clear", 0, 0, 2), ("⌫", "⌫", "edit", 0, 2, 1),
    ("÷", "/", "operator", 0, 3, 1),
    ("7", "7", "digit", 1, 0, 1), ("8", "8", "digit", 1, 1, 1),
    ("9", "9", "digit", 1, 2, 1), ("×", "*", "operator", 1, 3, 1),
    ("4", "4", "digit", 2, 0, 1), ("5", "5", "digit", 2, 1, 1),
    ("6", "6", "digit", 2, 2, 1), ("−", "-", "operator", 2, 3, 1),
    ("1", "1", "digit", 3, 0, 1), ("2", "2", "digit", 3, 1, 1),
    ("3", "3", "digit", 3, 2, 1), ("+", "+", "operator", 3, 3, 1),
    ("0", "0", "digit", 4, 0, 2), (".", ".", "edit", 4, 2, 1),
    ("=", "=", "equals", 4, 3, 1),
]

SPECIAL_KEYS = {
    "Return": "=", "KP_Enter": "=", "BackSpace": "⌫",
    "Escape": "C", "Delete": "C",
}


class CalculatorGUI:
    """Window layout, display updates and event handlers."""

    def __init__(self, root: tk.Tk, calculator: Calculator) -> None:
        self._root = root
        self._calculator = calculator
        root.title("Calculator")
        root.geometry("360x540")
        root.minsize(320, 480)
        root.configure(bg=BACKGROUND, padx=10, pady=10)
        root.columnconfigure(0, weight=1)
        root.rowconfigure(1, weight=1)
        self._result_font = tkfont.Font(family=FONT, size=36, weight="bold")
        self._build_display()
        self._build_buttons()
        root.bind("<Key>", self._on_key)
        self._refresh()

    def _build_display(self) -> None:
        frame = tk.Frame(self._root, bg=BACKGROUND)
        frame.grid(row=0, column=0, sticky="ew", pady=(8, 14))
        frame.columnconfigure(0, weight=1)
        self._expression = tk.Label(
            frame, bg=BACKGROUND, fg=MUTED, anchor="e", font=(FONT, 13), width=1
        )
        self._expression.grid(row=0, column=0, sticky="ew", padx=6)
        self._result = tk.Label(
            frame, bg=BACKGROUND, anchor="e", font=self._result_font,
            width=1, height=1,
        )
        self._result.grid(row=1, column=0, sticky="ew", padx=6)
        frame.bind("<Configure>", lambda _event: self._fit_result())

    def _build_buttons(self) -> None:
        pad = tk.Frame(self._root, bg=BACKGROUND)
        pad.grid(row=1, column=0, sticky="nsew")
        for index in range(4):
            pad.columnconfigure(index, weight=1, uniform="column")
        for index in range(5):
            pad.rowconfigure(index, weight=1, uniform="row")
        for label, key, style, row, column, span in BUTTONS:
            normal, hover, colour = STYLES[style]
            button = tk.Button(
                pad, text=label, bg=normal, fg=colour,
                activebackground=hover, activeforeground=colour,
                font=(FONT, 18), relief="flat", borderwidth=0,
                cursor="hand2", takefocus=False,
                command=lambda k=key: self._handle(k),
            )
            button.grid(row=row, column=column, columnspan=span,
                        sticky="nsew", padx=3, pady=3)
            button.bind("<Enter>", lambda e, c=hover: e.widget.config(bg=c))
            button.bind("<Leave>", lambda e, c=normal: e.widget.config(bg=c))

    def _on_key(self, event: tk.Event) -> None:
        key = SPECIAL_KEYS.get(event.keysym, event.char)
        if key == ",":
            key = "."
        # Ignore keys that mean nothing to a calculator (Shift, letters...).
        if key and (key in "0123456789.+-*/=" or key in ("C", "⌫")):
            if key != "C" or event.keysym in SPECIAL_KEYS:
                self._handle(key)

    def _handle(self, key: str) -> None:
        try:
            self._calculator.press(key)
        except ValueError:
            self._result.config(text="Invalid input", fg=ERROR)
            return
        self._refresh()

    def _refresh(self) -> None:
        self._expression.config(text=self._calculator.expression)
        colour = ERROR if self._calculator.has_error else TEXT
        self._result.config(text=self._calculator.display, fg=colour)
        self._fit_result()

    def _fit_result(self) -> None:
        """Shrink the result font until the text fits the window."""
        width = self._result.winfo_width() - 8
        size = 36
        self._result_font.configure(size=size)
        while (width > 50 and size > 14
               and self._result_font.measure(self._result.cget("text")) > width):
            size -= 2
            self._result_font.configure(size=size)
