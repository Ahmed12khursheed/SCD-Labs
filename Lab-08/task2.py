class SparseMatrix:
    def __init__(self, rows, columns):
        self.rows = rows
        self.columns = columns
        self.coo = []          # COO format: list of (row, column, value)

    def set(self, row, column, value):
        for i in range(len(self.coo)):
            if self.coo[i][0] == row and self.coo[i][1] == column:
                self.coo.pop(i)          # remove old value
                break
        if value != 0:
            self.coo.append((row, column, value))

    def get(self, row, column):
        for r, c, v in self.coo:
            if r == row and c == column:
                return v
        return 0

    def transpose(self):
        result = SparseMatrix(self.columns, self.rows)
        for r, c, v in self.coo:
            result.set(c, r, v)
        return result

    def add(self, other):
        result = SparseMatrix(self.rows, self.columns)
        for r, c, v in self.coo:
            result.set(r, c, v)
        for r, c, v in other.coo:
            result.set(r, c, result.get(r, c) + v)
        return result

    def to_dense(self):
        dense = [[0] * self.columns for _ in range(self.rows)]
        for r, c, v in self.coo:
            dense[r][c] = v
        return dense

    def non_zero_count(self):
        return len(self.coo)

    def to_csr(self):
        # CSR format: values, column indexes, row pointers
        values = []
        col_index = []
        row_ptr = [0]
        for i in range(self.rows):
            for j in range(self.columns):
                v = self.get(i, j)
                if v != 0:
                    values.append(v)
                    col_index.append(j)
            row_ptr.append(len(values))
        return values, col_index, row_ptr


S = SparseMatrix(4, 5)
S.set(0, 1, 3)
S.set(1, 3, 7)
S.set(2, 0, 5)
S.set(3, 4, 9)

print("Dense form:")
for row in S.to_dense():
    print(row)
print("Non-zero count:", S.non_zero_count())
print("S.get(1, 3) =", S.get(1, 3))
print("COO:", S.coo)
print("CSR:", S.to_csr())

print("Transpose:")
for row in S.transpose().to_dense():
    print(row)

T = SparseMatrix(4, 5)
T.set(0, 1, 4)
T.set(1, 1, 8)
print("S + T:")
for row in S.add(T).to_dense():
    print(row)