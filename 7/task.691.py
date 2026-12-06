import sys

def is_magic_square(matrix):
    size = len(matrix)
    if size == 0:
        return False
    for row in matrix:
        if len(row) != size:
            return False
    target_sum = sum(matrix[0])
    for row in matrix:
        if sum(row) != target_sum:
            return False
    for column in range(size):
        column_sum = 0
        for row in range(size):
            column_sum += matrix[row][column]
        if column_sum != target_sum:
            return False
    diagonal_sum = 0
    other_diagonal_sum = 0
    for i in range(size):
        diagonal_sum += matrix[i][i]
        other_diagonal_sum += matrix[i][size - 1 - i]
    return diagonal_sum == target_sum and other_diagonal_sum == target_sum

lines = sys.stdin.read().splitlines()
for line in lines:
    if line.strip():
        matrix = []
        for row in line.split(","):
            matrix.append(list(map(int, row.split())))
        print(is_magic_square(matrix))
