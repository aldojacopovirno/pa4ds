# Assignment
# Write a recursive function wavg() that takes a list of numbers a1, a2, ..., an
# and returns their weighted average w, defined as the sum of each number divided
# by its position: w = a1/1 + a2/2 + ... + an/n. Display the result for some
# lists.
#
# Solution

# position is the place of the first number of the list in the original one. It
# starts from 1, as in the formula, and not from 0 like a Python index.
def wavg(numbers: list[float], position: int = 1) -> float:
    """Return the sum of each number divided by its position, using recursion."""
    # Base case: 0 leaves a sum unchanged, so it is the result of an empty list.
    if len(numbers) == 0:
        return 0.0

    # The slice loses the original positions, so the next one is passed along.
    return numbers[0] / position + wavg(numbers[1:], position + 1)


def main() -> None:
    """Display the weighted average of some sample lists."""
    for numbers in [[6, 4, 9], [7], []]:
        print(f"Weighted average of {numbers}: {wavg(numbers):.2f}")


if __name__ == "__main__":
    main()
