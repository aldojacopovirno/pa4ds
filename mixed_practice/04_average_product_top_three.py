# Assignment
# Read floating-point numbers from the user until 0 is entered, and store them in
# a list. Then write three functions: one that calculates the average of the
# numbers, a recursive one that calculates their product, and an iterative one
# that returns the three largest distinct numbers in descending order. If there
# are fewer than three distinct numbers, return all of them. Display the results,
# and handle an empty list.
#
# Solution

SENTINEL = 0
TOP_SIZE = 3


def average(numbers: list[float]) -> float:
    """Return the arithmetic mean of a nonempty list."""
    return sum(numbers) / len(numbers)


def recursive_product(numbers: list[float]) -> float:
    """Return the product of all the numbers in the list."""
    # Base case: 1 leaves a multiplication unchanged, so it is the product of
    # an empty list.
    if len(numbers) == 0:
        return 1

    # The slice is one item shorter, so the calls move toward the empty list.
    return numbers[0] * recursive_product(numbers[1:])


def three_largest_distinct(numbers: list[float]) -> list[float]:
    """Return up to three distinct numbers, from the largest to the smallest."""
    # largest is always sorted in descending order and never has duplicates.
    largest: list[float] = []

    for number in numbers:
        if number in largest:
            continue

        # Move past the values that are larger than the current number.
        position = 0
        while position < len(largest) and largest[position] > number:
            position += 1

        largest.insert(position, number)

        # With a fourth value in the list, the last one is the smallest: drop it.
        if len(largest) > TOP_SIZE:
            largest.pop()

    return largest


def main() -> None:
    """Read the numbers and display the result of each function."""
    numbers: list[float] = []

    while True:
        try:
            number = float(input("Enter a number (0 to stop): "))
        except ValueError:
            print("That is not a number.")
            continue

        if number == SENTINEL:
            break

        numbers.append(number)

    if len(numbers) == 0:
        print("No numbers entered.")
    else:
        print(f"Numbers: {numbers}")
        print(f"Average: {average(numbers):.2f}")
        print(f"Product: {recursive_product(numbers):.2f}")
        print(f"Three largest distinct numbers: {three_largest_distinct(numbers)}")


if __name__ == "__main__":
    main()
