# GUI Digital Calculator (OOP course, Project 1)

A desktop calculator written in Python with tkinter. It needs Python 3.8 or
newer and no extra packages.

## Files

| File | Contents |
|---|---|
| `operations.py` | `Operation` and its four subclasses |
| `calculator.py` | `Calculator` engine (no GUI code) |
| `gui.py` | `CalculatorGUI` |
| `main.py` | Entry point |
| `test_calculator.py` | Unit tests |
| `UML.md` | Class diagrams |

## Run on Windows PowerShell

1. Extract the ZIP file (right-click, then **Extract All**).
2. Open the extracted `calculator_project` folder in File Explorer.
3. Right-click an empty space and choose **Open in Terminal**.
4. Check Python: `py --version`
5. Start the app: `py main.py`
6. Run the tests: `py -m unittest -v`

If `py` is not recognised, install Python from python.org, keeping the Tcl/Tk
option selected.

## User guide

| Action | Button | Keyboard |
|---|---|---|
| Digits and decimal point | `0`-`9`, `.` | `0`-`9`, `.` or `,` |
| Operators | `+` `−` `×` `÷` | `+` `-` `*` `/` |
| Calculate | `=` | Enter or `=` |
| Delete last typed digit | `⌫` | Backspace |
| Clear all | `C` | Escape or Delete |

- Operations are applied **left to right**, like a basic desktop calculator:
  `5 + 3 × 2 =` gives **16**, not 11.
- Pressing two operators in a row keeps the last one: `5 + × 2 =` gives 10.
- After `=`, an operator continues from the result; a digit starts again.
- After an error such as division by zero, type a digit or press `C`.
- Numbers are limited to 15 typed digits. Results use floating-point
  arithmetic and show up to 15 significant digits.

## OOP design decisions

- **Abstraction:** `Operation` (an `ABC`) states that an operation can
  `execute(a, b)` without saying how. It cannot be instantiated.
- **Inheritance:** `Add`, `Subtract`, `Multiply` and `Divide` inherit from it.
- **Polymorphism:** `Calculator._apply` calls `execute()` on whichever object
  is pending, with no `if` chain over operator types.
- **Encapsulation:** engine state is held in underscore-prefixed (private by
  convention) attributes, read through properties and changed through methods.
- **Separation of concerns:** the GUI only sends key presses and shows text.
  `calculator.py` never imports tkinter, so it can be tested without a window.
- **Composition:** `Calculator` creates and owns its operation objects.

To add an operation, write a new `Operation` subclass, register it in
`Calculator._operations`, and add its button (and key) in `gui.py`.

## Testing plan

Automated tests cover each operation, chained and consecutive operators,
decimals, clear and backspace, division by zero, overflow, the digit limit and
invalid input.

Manual GUI checks:

1. Every button responds and changes colour on hover.
2. Each keyboard shortcut in the table above works.
3. A long result shrinks to fit, including after resizing the window.
4. `7 ÷ 0 =` shows a red message, and typing a digit recovers.
