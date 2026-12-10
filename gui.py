"""Tkinter GUI for the calculator app.

Run with ``python3 gui.py``. Requires tkinter (``sudo apt install python3-tk``
on Debian/Ubuntu).
"""

try:
    import tkinter as tk
except ImportError as exc:  # pragma: no cover - environment dependent
    raise SystemExit(
        "tkinter is not installed. On Debian/Ubuntu run: "
        "sudo apt install python3-tk. Alternatively, use cli.py."
    ) from exc

from calculator import evaluate

BUTTONS = [
    ("7", "8", "9", "/", "C"),
    ("4", "5", "6", "*", "("),
    ("1", "2", "3", "-", ")"),
    ("0", ".", "=", "+", "**"),
]


class CalculatorApp:
    def __init__(self, root):
        self.root = root
        root.title("Calculator")
        root.resizable(False, False)

        self.display = tk.Entry(
            root, font=("monospace", 20), justify="right", bd=8, relief=tk.SUNKEN
        )
        self.display.grid(row=0, column=0, columnspan=5, padx=8, pady=8, sticky="nsew")
        self.display.bind("<Return>", lambda _event: self.calculate())
        self.display.focus_set()

        for row_index, row in enumerate(BUTTONS, start=1):
            for column_index, label in enumerate(row):
                button = tk.Button(
                    root,
                    text=label,
                    width=5,
                    height=2,
                    font=("monospace", 14),
                    command=lambda value=label: self.on_button(value),
                )
                button.grid(row=row_index, column=column_index, padx=2, pady=2)

    def on_button(self, label):
        if label == "C":
            self.display.delete(0, tk.END)
        elif label == "=":
            self.calculate()
        else:
            self.display.insert(tk.END, label)

    def calculate(self):
        expression = self.display.get()
        try:
            result = evaluate(expression)
        except (ValueError, ZeroDivisionError):
            result = "Error"
        self.display.delete(0, tk.END)
        self.display.insert(0, str(result))


def main():
    root = tk.Tk()
    CalculatorApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
