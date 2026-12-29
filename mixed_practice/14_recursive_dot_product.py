# Assignment
# Write three functions: read_array(), which reads n numbers from the user with a
# loop and returns them in an array, f(), which takes an array and returns a new
# one with the value computed from each element, and dot_product(), which returns
# the dot product of two arrays using recursion, reducing the problem at each
# call. Ask the user for a positive integer n < 20, read an array x1 of n numbers,
# store the result of f(x1) into x2, and display the dot product of x2 with itself.
#
# Solution

def read_n() -> int:
    """Ask for an integer between 1 and 19 until the input is valid."""
    while True:
        try:
            n = int(input("Integer between 1 and 19: "))
        except ValueError:
            print("That is not an integer.")
            continue

        if 0 < n < 20:
            return n

        print("The number must be between 1 and 19.")


def read_array(n: int) -> list[float]:
    """Ask for n numbers and return them in a list."""
    numbers: list[float] = []

    # The list grows only with a valid number, so an error repeats the same request.
    while len(numbers) < n:
        try:
            number = float(input(f"Number {len(numbers) + 1} of {n}: "))
        except ValueError:
            print("That is not a number.")
            continue

        numbers.append(number)

    return numbers


def f(x: list[float]) -> list[float]:
    """Return a new array with the value computed from each element of x."""
    # Placeholder: replace the first "value" with the formula to compute.
    return [value for value in x]


def dot_product(x1: list[float], x2: list[float]) -> float:
    """Return the dot product of two arrays of the same length, using recursion."""
    if len(x1) != len(x2):
        raise ValueError("The arrays must have the same length.")

    # Base case: there is nothing left to multiply.
    if len(x1) == 0:
        return 0

    # Multiply the first elements, then let the next call handle the shorter rest.
    return x1[0] * x2[0] + dot_product(x1[1:], x2[1:])


def main() -> None:
    """Read an array and display the dot product of f(x1) with itself."""
    n = read_n()
    x1 = read_array(n)
    x2 = f(x1)

    print(f"Dot product: {dot_product(x2, x2)}")


if __name__ == "__main__":
    main()
