# Assignment
# A wine store sells wines from 7 countries. A box can contain at most 10 bottles,
# from at most 4 different countries, and is represented by a list of integers:
# the position is the country, the value is the number of its bottles. Write a
# function reduce() that takes a box and returns a new one that satisfies the
# constraints, removing as few bottles as possible and leaving the box as balanced
# as possible, e.g. [3, 2, 0, 0, 10, 8, 1] becomes [3, 2, 0, 0, 3, 2, 0]. Then
# write a function prune() that does the same for the bouquets of a florist, who
# sells 6 types of flowers: a bouquet can contain at most 12 flowers, of at most 3
# different types, e.g. [5, 3, 1, 0, 7, 0] becomes [5, 3, 0, 0, 4, 0]. Display the
# results for some boxes and bouquets.
#
# Solution

MAX_COUNTRIES = 4
MAX_BOTTLES = 10
MAX_FLOWER_TYPES = 3
MAX_FLOWERS = 12


# The two problems differ only in their limits, so they share this function.
def fit_limits(quantities: list[int], max_types: int, max_items: int) -> list[int]:
    """Return a balanced copy of the list that satisfies both limits."""
    result = list(quantities)

    # Order the positions from the largest quantity to the smallest. Keeping the
    # types with the largest quantities removes as few items as possible.
    positions = sorted(range(len(result)), key=lambda i: result[i], reverse=True)
    for position in positions[max_types:]:
        result[position] = 0

    # Taking one item at a time from the largest quantity evens out the types. The
    # total decreases at every step, so the loop stops as soon as it is allowed.
    while sum(result) > max_items:
        largest = max(result)

        # In case of a tie, choose the last position, as in the examples.
        last_position = max(i for i in range(len(result)) if result[i] == largest)
        result[last_position] -= 1

    return result


def reduce(box: list[int]) -> list[int]:
    """Return a box of wine that satisfies the limits of the store."""
    return fit_limits(box, MAX_COUNTRIES, MAX_BOTTLES)


def prune(bouquet: list[int]) -> list[int]:
    """Return a bouquet that satisfies the limits of the florist."""
    return fit_limits(bouquet, MAX_FLOWER_TYPES, MAX_FLOWERS)


def main() -> None:
    """Display the results for some sample boxes and bouquets."""
    # The last box already satisfies the constraints, so it does not change.
    for box in [[3, 2, 0, 0, 10, 8, 1], [1, 1, 1, 1, 1, 1, 1], [0, 4, 0, 3, 0, 0, 2]]:
        print(f"Box: {box} -> {reduce(box)}")

    for bouquet in [[5, 3, 1, 0, 7, 0], [0, 20, 0, 0, 0, 0], [2, 0, 4, 0, 0, 1]]:
        print(f"Bouquet: {bouquet} -> {prune(bouquet)}")


if __name__ == "__main__":
    main()
