# Calculator App

A simple calculator app in Python. Implements GitHub issue #1.

## Features

- Safe evaluation of arithmetic expressions: `+`, `-`, `*`, `/`, `//`, `%`, `**`, parentheses, unary `+`/`-`
- Interactive command-line interface
- Optional tkinter GUI
- Standard library only — no dependencies

## Usage

### CLI

```bash
python3 cli.py
```

Then type expressions and press Enter:

```
>>> 2 + 3 * 4
14
>>> (10 - 4) / 2
3.0
>>> quit
```

### GUI

```bash
python3 gui.py
```

Requires tkinter (`sudo apt install python3-tk` on Debian/Ubuntu; included by
default on macOS and Windows Python installs).

### As a library

```python
from calculator import evaluate, add, subtract, multiply, divide

evaluate("2 + 3 * 4")  # 14
divide(10, 2)          # 5.0
```

## Running tests

```bash
python3 -m unittest -v
```

## Files

| File               | Purpose                                    |
| ------------------ | ------------------------------------------ |
| `calculator.py`    | Core operations and expression evaluation  |
| `exponential.py`   | Powers, roots, e^x, and logarithms         |
| `cli.py`           | Interactive command-line interface         |
| `gui.py`           | Tkinter GUI                                |
| `test_calculator.py` | Unit tests (unittest)                    |
| `test_exponential.py` | Unit tests (pytest)                     |
