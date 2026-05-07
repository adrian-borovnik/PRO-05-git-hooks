# Matrix Calculator

A small Python project that implements a `Matrix` class supporting common matrix operations, with unit tests and a [`just`](https://github.com/casey/just) task runner.

## Features

The `Matrix` class supports:

- **Construction** from a 2D list, with validation for empty and jagged input
- **Addition** (`a + b`) — element-wise, requires matching dimensions
- **Subtraction** (`a - b`) — element-wise, requires matching dimensions
- **Multiplication** (`a * b`):
  - element-wise when `b` is a `Matrix` of the same shape
  - scalar multiplication when `b` is an `int` or `float`
- **Dot product** (`a.dot(b)`) — standard matrix multiplication, requires `a.cols == b.rows`
- **Equality** (`a == b`) — value comparison
- **Pretty printing** via `repr` / `print`

## Project structure

```
.
├── main.py        # Matrix class and a demo entry point
├── test_main.py   # unittest suite for the Matrix class
├── justfile       # task runner recipes
└── README.md
```

## Requirements

- Python 3.8+
- [`just`](https://github.com/casey/just) (optional, for the task runner)

No third-party dependencies.

## Usage

### With `just`

```sh
just          # runs the demo (default recipe)
just run      # runs the demo
just test     # runs the unit tests
```

### Without `just`

```sh
python3 main.py
python3 -m unittest test_main.py -v
```

## Example

```python
from main import Matrix

a = Matrix([[1, 2], [3, 4]])
b = Matrix([[5, 6], [7, 8]])

print(a + b)        # element-wise addition
print(a - b)        # element-wise subtraction
print(a * b)        # element-wise multiplication
print(a * 3)        # scalar multiplication
print(a.dot(b))     # dot product
```

Running `python3 main.py` prints a demonstration of each operation against two sample matrices.

## Tests

The test suite in `test_main.py` covers:

- Construction (dimensions, empty input, jagged rows, defensive copying)
- Addition and subtraction (correctness and dimension mismatch errors)
- Multiplication (scalar with `int` and `float`, element-wise, dimension mismatch)
- Dot product (square, rectangular, identity, dimension mismatch)
- Equality (equal, not equal, comparison with non-`Matrix` types)

Run with `just test` or `python3 -m unittest test_main.py -v`.
