# Adding comment for testing commit hooks


class Matrix:
    def __init__(self, data):
        if not data or not data[0]:
            raise ValueError("Matrix cannot be empty")
        row_len = len(data[0])
        if any(len(row) != row_len for row in data):
            raise ValueError("All rows must have the same length")
        self.data = [list(row) for row in data]
        self.rows = len(data)
        self.cols = row_len

    def __add__(self, other):
        if (self.rows, self.cols) != (other.rows, other.cols):
            raise ValueError("Matrix dimensions must match for addition")
        return Matrix(
            [
                [self.data[i][j] + other.data[i][j] for j in range(self.cols)]
                for i in range(self.rows)
            ]
        )

    def __sub__(self, other):
        if (self.rows, self.cols) != (other.rows, other.cols):
            raise ValueError("Matrix dimensions must match for subtraction")
        return Matrix(
            [
                [self.data[i][j] - other.data[i][j] for j in range(self.cols)]
                for i in range(self.rows)
            ]
        )

    def __mul__(self, other):
        if isinstance(other, (int, float)):
            return Matrix(
                [
                    [self.data[i][j] * other for j in range(self.cols)]
                    for i in range(self.rows)
                ]
            )
        if isinstance(other, Matrix):
            if (self.rows, self.cols) != (other.rows, other.cols):
                raise ValueError(
                    "Matrix dimensions must match for element-wise multiplication"
                )
            return Matrix(
                [
                    [self.data[i][j] * other.data[i][j] for j in range(self.cols)]
                    for i in range(self.rows)
                ]
            )
        return NotImplemented

    def dot(self, other):
        if self.cols != other.rows:
            raise ValueError(
                f"Cannot compute dot product: {self.rows}x{self.cols} and {other.rows}x{other.cols}"
            )
        return Matrix(
            [
                [
                    sum(self.data[i][k] * other.data[k][j] for k in range(self.cols))
                    for j in range(other.cols)
                ]
                for i in range(self.rows)
            ]
        )

    def __eq__(self, other):
        return isinstance(other, Matrix) and self.data == other.data

    def __repr__(self):
        width = max(len(str(v)) for row in self.data for v in row)
        lines = [
            "[ " + "  ".join(str(v).rjust(width) for v in row) + " ]"
            for row in self.data
        ]
        return "\n".join(lines)


def main():
    a = Matrix([[1, 2], [3, 4]])
    b = Matrix([[5, 6], [7, 8]])

    print("Matrix A:")
    print(a)
    print("\nMatrix B:")
    print(b)

    print("\nA + B:")
    print(a + b)

    print("\nA - B:")
    print(a - b)

    print("\nA * B (element-wise):")
    print(a * b)

    print("\nA * 3 (scalar):")
    print(a * 3)

    print("\nA . B (dot product):")
    print(a.dot(b))


if __name__ == "__main__":
    main()
