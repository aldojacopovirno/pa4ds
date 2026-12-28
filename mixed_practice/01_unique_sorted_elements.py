# Assignment
# Write a function that takes a list and returns a new list with the unique
# elements of the first list, sorted from smallest to largest, e.g.
# [5, 7, 1, 3, 3, 3, 3, 4, 5, 2, 1] becomes [1, 2, 3, 4, 5, 7]. Display the result
# for some lists.
#
# Solution

def unique_sort(elements: list) -> list:
    """Return a new list with unique elements sorted in ascending order."""
    # set removes duplicates; sorted returns a new list in ascending order.
    return sorted(set(elements))


def main() -> None:
    """Display unique sorted elements for some sample lists."""
    for items in [[5, 7, 1, 3, 3, 3, 3, 4, 5, 2, 1], [4, -1, 0, -1, 4], []]:
        print(f"Input: {items} -> Unique sorted: {unique_sort(items)}")


if __name__ == "__main__":
    main()
