# Assignment
# Write a function freqorder() that takes a list of integers and returns a new list
# with the same values, ordered from the most frequent to the least frequent, e.g.
# [3, 1, 3, 1, 3, 2] becomes [3, 3, 3, 1, 1, 2]. Values with the same frequency are
# in ascending order. Display the result for some lists.
#
# Solution

from collections import Counter


# key is a function that returns the value to compare for each item.
def insertion_sort(items: list, key) -> None:
    """Sort the list in place by the key of its items."""
    # The items before position i are already sorted.
    for i in range(1, len(items)):
        current = items[i]
        j = i - 1

        # Shift the larger items one place to the right, to make room for current.
        while j >= 0 and key(items[j]) > key(current):
            items[j + 1] = items[j]
            j -= 1

        items[j + 1] = current


def freqorder(numbers: list[int]) -> list[int]:
    """Return a new list with the most frequent values first."""
    # Counter is a dictionary from each value to the number of times it occurs.
    frequency = Counter(numbers)

    # Sort a copy, so that the list received from the caller does not change.
    ordered = list(numbers)

    # Tuples are compared item by item: the value matters only when two frequencies
    # are equal. Without it, [1, 2, 1, 2] would not keep equal values together.
    insertion_sort(ordered, key=lambda number: (-frequency[number], number))

    return ordered


def main() -> None:
    """Display some sample lists ordered by frequency."""
    for numbers in [[3, 1, 3, 1, 3, 2], [1, 2, 1, 2, 5], []]:
        print(f"{numbers} by frequency: {freqorder(numbers)}")


if __name__ == "__main__":
    main()
