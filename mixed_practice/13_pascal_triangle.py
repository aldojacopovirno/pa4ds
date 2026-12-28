# Assignment
# Pascal's triangle is a triangular array of numbers. Its first row contains only
# the number 1. Each entry of the following rows is the sum of the two entries
# above it, on the left and on the right, where a missing entry counts as 0.
# Ask the user for the number of rows and display the triangle, centering each
# row.
#
# Solution

def build_triangle(row_count: int) -> list[list[int]]:
    """Return the first rows of Pascal's triangle."""
    rows = [[1]]

    while len(rows) < row_count:
        # A zero on each side stands for the missing entries, so the first and
        # the last number of the row follow the same rule as all the others.
        padded = [0] + rows[-1] + [0]

        # Adding each pair of neighbors gives one entry more than the row above.
        rows.append([padded[i] + padded[i + 1] for i in range(len(padded) - 1)])

    return rows


def display_triangle(rows: list[list[int]]) -> None:
    """Print the rows, centered on the width of the last one."""
    lines = [" ".join(str(number) for number in row) for row in rows]

    # The last line is the longest, so it sets the width of the triangle.
    width = len(lines[-1])

    for line in lines:
        print(line.center(width))


def main() -> None:
    """Ask for the number of rows and display the triangle."""
    try:
        row_count = int(input("Number of rows: "))
    except ValueError:
        print("That is not an integer.")
    else:
        if row_count < 1:
            print("The number of rows must be positive.")
        else:
            display_triangle(build_triangle(row_count))


if __name__ == "__main__":
    main()
