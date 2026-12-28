# Assignment
# A square matrix, stored as a list of rows, is upper triangular if all the
# entries below its main diagonal are 0. Write four functions: one that checks if
# a square matrix is upper triangular, one that returns the determinant of an
# upper triangular matrix, one that returns its transpose, built without any
# ready-made function, and one that solves the system of linear equations
# matrix * x = vector by back-substitution: solve the last equation, which has a
# single unknown, then substitute its value into the equation above, and so on.
# The determinant and the transpose are None if the matrix is not upper
# triangular. Display the results for some matrices.
#
# Solution

def is_upper_triangular(matrix: list[list[float]]) -> bool:
    """Return True if all the entries below the main diagonal are 0."""
    n = len(matrix)

    for row in matrix:
        if len(row) != n:
            raise ValueError("the matrix must be square.")

    for i in range(n):
        # In row i, the entries below the diagonal are in the columns before i.
        for j in range(i):
            if matrix[i][j] != 0:
                return False

    return True


# No type hint for the result, which is a number or None.
def det_if_triangular(matrix: list[list[float]]):
    """Return the determinant, or None if the matrix is not upper triangular."""
    if not is_upper_triangular(matrix):
        return None

    # In a triangular matrix, the determinant is the product of the diagonal.
    determinant = 1
    for i in range(len(matrix)):
        determinant *= matrix[i][i]

    return determinant


# No type hint for the result, which is a matrix or None.
def tra_if_triangular(matrix: list[list[float]]):
    """Return the transpose, or None if the matrix is not upper triangular."""
    if not is_upper_triangular(matrix):
        return None

    n = len(matrix)

    # Row j of the transpose is column j of the matrix: j stays fixed while i
    # moves down the rows.
    return [[matrix[i][j] for i in range(n)] for j in range(n)]


def solve_upper_triangular_system(
    matrix: list[list[float]], vector: list[float]
) -> list[float]:
    """Return the only solution x of the system matrix * x = vector."""
    if not is_upper_triangular(matrix):
        raise ValueError("the matrix must be upper triangular.")
    if len(vector) != len(matrix):
        raise ValueError("the vector must have one value for each row.")

    n = len(matrix)
    solution = [0.0] * n

    # Go from the last equation to the first, finding one unknown at a time.
    for i in range(n - 1, -1, -1):
        # The unknown is divided by the diagonal entry, which cannot be 0.
        if matrix[i][i] == 0:
            raise ValueError("there is no unique solution, due to a 0 on the diagonal.")

        # The unknowns after position i already have a value: add up their terms,
        # to move them to the other side of the equation.
        known_terms = 0
        for j in range(i + 1, n):
            known_terms += matrix[i][j] * solution[j]

        solution[i] = (vector[i] - known_terms) / matrix[i][i]

    return solution


def main() -> None:
    """Display the results for a triangular, a full, and a singular matrix."""
    triangular = [[2, 1, -1], [0, 3, 2], [0, 0, 4]]
    full = [[1, 2], [3, 4]]
    singular = [[1, 2], [0, 0]]

    for matrix in [triangular, full, singular]:
        print(f"Matrix: {matrix}")
        print(f"  Upper triangular: {is_upper_triangular(matrix)}")
        print(f"  Determinant: {det_if_triangular(matrix)}")
        print(f"  Transpose: {tra_if_triangular(matrix)}")

    vector = [3, 13, 8]
    print(f"Solution of {triangular} * x = {vector}:")
    print(f"  x = {solve_upper_triangular_system(triangular, vector)}")

    # The other two matrices are rejected, each for a different reason.
    for matrix in [full, singular]:
        try:
            solve_upper_triangular_system(matrix, [5, 6])
        except ValueError as error:
            print(f"Error with {matrix}: {error}")


if __name__ == "__main__":
    main()
