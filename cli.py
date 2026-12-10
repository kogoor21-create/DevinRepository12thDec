"""Interactive command-line calculator.

Type arithmetic expressions (e.g. ``2 + 3 * 4``) and press Enter to see the
result. Type ``quit`` or press Ctrl-D/Ctrl-C to exit.
"""

from calculator import evaluate

BANNER = "Simple Calculator — enter an expression, or 'quit' to exit."


def main():
    print(BANNER)
    while True:
        try:
            expression = input(">>> ").strip()
        except (EOFError, KeyboardInterrupt):
            print()
            break
        if not expression:
            continue
        if expression.lower() in {"quit", "exit", "q"}:
            break
        try:
            print(evaluate(expression))
        except (ValueError, ZeroDivisionError) as exc:
            print(f"Error: {exc}")


if __name__ == "__main__":
    main()
