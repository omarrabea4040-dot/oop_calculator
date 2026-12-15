"""Application entry point."""
import tkinter as tk

from calculator import Calculator
from gui import CalculatorGUI


def main() -> None:
    """Create the window and start the event loop."""
    root = tk.Tk()
    CalculatorGUI(root, Calculator())
    root.mainloop()


if __name__ == "__main__":
    main()
