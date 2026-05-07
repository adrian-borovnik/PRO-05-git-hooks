import unittest

from main import Matrix


class TestMatrixConstruction(unittest.TestCase):
    def test_dimensions(self):
        m = Matrix([[1, 2, 3], [4, 5, 6]])
        self.assertEqual(m.rows, 2)
        self.assertEqual(m.cols, 3)

    def test_empty_raises(self):
        with self.assertRaises(ValueError):
            Matrix([])
        with self.assertRaises(ValueError):
            Matrix([[]])

    def test_jagged_raises(self):
        with self.assertRaises(ValueError):
            Matrix([[1, 2], [3]])

    def test_data_is_copied(self):
        source = [[1, 2], [3, 4]]
        m = Matrix(source)
        source[0][0] = 99
        self.assertEqual(m.data[0][0], 1)


class TestMatrixAddition(unittest.TestCase):
    def test_add(self):
        a = Matrix([[1, 2], [3, 4]])
        b = Matrix([[5, 6], [7, 8]])
        self.assertEqual(a + b, Matrix([[6, 8], [10, 12]]))

    def test_add_dimension_mismatch(self):
        a = Matrix([[1, 2]])
        b = Matrix([[1], [2]])
        with self.assertRaises(ValueError):
            a + b


class TestMatrixSubtraction(unittest.TestCase):
    def test_sub(self):
        a = Matrix([[5, 6], [7, 8]])
        b = Matrix([[1, 2], [3, 4]])
        self.assertEqual(a - b, Matrix([[4, 4], [4, 4]]))

    def test_sub_dimension_mismatch(self):
        a = Matrix([[1, 2]])
        b = Matrix([[1], [2]])
        with self.assertRaises(ValueError):
            a - b


class TestMatrixMultiplication(unittest.TestCase):
    def test_scalar_int(self):
        a = Matrix([[1, 2], [3, 4]])
        self.assertEqual(a * 3, Matrix([[3, 6], [9, 12]]))

    def test_scalar_float(self):
        a = Matrix([[1, 2], [3, 4]])
        self.assertEqual(a * 0.5, Matrix([[0.5, 1.0], [1.5, 2.0]]))

    def test_elementwise(self):
        a = Matrix([[1, 2], [3, 4]])
        b = Matrix([[5, 6], [7, 8]])
        self.assertEqual(a * b, Matrix([[5, 12], [21, 32]]))

    def test_elementwise_dimension_mismatch(self):
        a = Matrix([[1, 2]])
        b = Matrix([[1], [2]])
        with self.assertRaises(ValueError):
            a * b


class TestMatrixDot(unittest.TestCase):
    def test_square(self):
        a = Matrix([[1, 2], [3, 4]])
        b = Matrix([[5, 6], [7, 8]])
        self.assertEqual(a.dot(b), Matrix([[19, 22], [43, 50]]))

    def test_rectangular(self):
        a = Matrix([[1, 2, 3], [4, 5, 6]])
        b = Matrix([[7, 8], [9, 10], [11, 12]])
        self.assertEqual(a.dot(b), Matrix([[58, 64], [139, 154]]))

    def test_identity(self):
        a = Matrix([[1, 2], [3, 4]])
        identity = Matrix([[1, 0], [0, 1]])
        self.assertEqual(a.dot(identity), a)

    def test_dimension_mismatch(self):
        a = Matrix([[1, 2], [3, 4]])
        b = Matrix([[1, 2, 3]])
        with self.assertRaises(ValueError):
            a.dot(b)


class TestMatrixEquality(unittest.TestCase):
    def test_equal(self):
        self.assertEqual(Matrix([[1, 2]]), Matrix([[1, 2]]))

    def test_not_equal(self):
        self.assertNotEqual(Matrix([[1, 2]]), Matrix([[1, 3]]))

    def test_not_equal_to_non_matrix(self):
        self.assertNotEqual(Matrix([[1, 2]]), [[1, 2]])


if __name__ == "__main__":
    unittest.main()
