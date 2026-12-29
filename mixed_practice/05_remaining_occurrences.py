# Assignment
# Write a function duplicates() that takes a list and returns a new list, whose
# i-th element is the number of times the i-th element of the first list occurs
# from position i to the end, e.g. ['a', 'b', 'a', 'c'] becomes [2, 1, 1, 1].
# Display the result for some lists.
#
# Solution

def duplicates(items: list) -> list[int]:
    """Return how many times each element occurs from its position onward."""
    # items[i:] starts from the element itself, so every count is at least 1.
    return [items[i:].count(items[i]) for i in range(len(items))]


def main() -> None:
    """Display the remaining occurrences of each element of some sample lists."""
    for items in [['a', 'b', 'a', 'c'], ['a', 'b', 'a', 'b'], [7, 7, 7], ['x'], []]:
        print(f"{items} -> {duplicates(items)}")


if __name__ == "__main__":
    main()
