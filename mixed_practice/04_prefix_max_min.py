# Assignment
# Write a program to create a list whose i-th element is the maximum minus 1 of
# the first i elements from an input list, and another list whose i-th element
# is the minimum plus 1 of the first i elements. For example, given
# [5, 1, -3, 8, 5, 9, 18, 3, -10, -10, 17, 41, 22, -4, -4, -15, 0], the outputs
# are [4, 4, 4, 7, 7, 8, 17, 17, 17, 17, 17, 40, 40, 40, 40, 40, 40] and
# [6, 2, -2, -2, -2, -2, -2, -2, -9, -9, -9, -9, -9, -9, -9, -14, -14].
#
# Solution

def max_elements(items: list[int]) -> list[int]:
    """Return a list with max(first i elements) - 1 for each position."""
    # items[:i] holds the first i elements, with i running from 1 to len(items).
    return [max(items[:i]) - 1 for i in range(1, len(items) + 1)]


def min_elements(items: list[int]) -> list[int]:
    """Return a list with min(first i elements) + 1 for each position."""
    return [min(items[:i]) + 1 for i in range(1, len(items) + 1)]


def main() -> None:
    """Display prefix max - 1 and prefix min + 1 for a sample list."""
    numbers = [5, 1, -3, 8, 5, 9, 18, 3, -10, -10, 17, 41, 22, -4, -4, -15, 0]

    print(f"Input list: {numbers}")
    print(f"Prefix max - 1: {max_elements(numbers)}")
    print(f"Prefix min + 1: {min_elements(numbers)}")


if __name__ == "__main__":
    main()
