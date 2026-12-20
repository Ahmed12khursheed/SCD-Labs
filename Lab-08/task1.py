class Matrix:
    def __init__(self, rows, columns, fill_value=0):
        self.rows = rows
        self.columns = columns
        self.data = [[fill_value] * columns for _ in range(rows)]

    def get(self, row, column):
        return self.data[row][column]

    def set(self, row, column, value):
        self.data[row][column] = value

    def add(self, other):
        result = Matrix(self.rows, self.columns)
        for i in range(self.rows):
            for j in range(self.columns):
                result.data[i][j] = self.data[i][j] + other.data[i][j]
        return result

    def multiply(self, other):
        result = Matrix(self.rows, other.columns)
        for i in range(self.rows):
            for j in range(other.columns):
                for k in range(self.columns):
                    result.data[i][j] += self.data[i][k] * other.data[k][j]
        return result

    def transpose(self):
        result = Matrix(self.columns, self.rows)
        for i in range(self.rows):
            for j in range(self.columns):
                result.data[j][i] = self.data[i][j]
        return result

    def display(self):
        for row in self.data:
            print(row)


A = Matrix(2, 3)
B = Matrix(2, 3)
values_a = [[1, 3, 5], [2, 4, 6]]
values_b = [[7, 9, 11], [8, 10, 12]]
for i in range(2):
    for j in range(3):
        A.set(i, j, values_a[i][j])
        B.set(i, j, values_b[i][j])

print("Matrix A:")
A.display()
print("Matrix B:")
B.display()
print("A.get(1, 2) =", A.get(1, 2))
print("A + B:")
A.add(B).display()
print("Transpose of A:")
A.transpose().display()
print("A x transpose(B):")
A.multiply(B.transpose()).display()