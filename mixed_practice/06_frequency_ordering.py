# Assignment
# Write a function freqorder() that takes a list of integers and returns a new list
# with the same values, ordered from the most frequent to the least frequent, e.g.
# [3, 1, 3, 1, 3, 2] becomes [3, 3, 3, 1, 1, 2]. Values with the same frequency are
# in ascending order. Display the result for some lists.
#
# Solution

from collections import Counter


def freqorder(numbers: list[int]) -> list[int]:
    """Return a new list with the most frequent values first."""
    # Counter is a dictionary from each value to the number of times it occurs.
    frequency = Counter(numbers)

    # Tuples are compared item by item: the value matters only when two frequencies
    # are equal. sorted() returns a new list, so the input list does not change.
    return sorted(numbers, key=lambda number: (-frequency[number], number))


def main() -> None:
    """Display some sample lists ordered by frequency."""
    for numbers in [[3, 1, 3, 1, 3, 2], [1, 2, 1, 2, 5], []]:
        print(f"{numbers} by frequency: {freqorder(numbers)}")


if __name__ == "__main__":
    main()
