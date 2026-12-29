# Assignment
# The built-in function zip() pairs the items of two lists. Write your own version
# of it: a function zap() that takes two lists a and b of the same length and
# returns a list of tuples, where each tuple contains the items of a and b that are
# in the same position, e.g. zap([0, 1, 2, 3], [5, 6, 7, 8]) returns
# [(0, 5), (1, 6), (2, 7), (3, 8)]. Test it on some lists.
#
# Solution

def zap(a: list, b: list) -> list[tuple]:
    """Return the pairs of items that are in the same position in a and b."""
    # zip would stop at the end of the shorter list, without reporting an error.
    if len(a) != len(b):
        raise ValueError("The lists must have the same length.")

    # The same index i is valid in both lists, since their lengths are equal.
    return [(a[i], b[i]) for i in range(len(a))]


def main() -> None:
    """Compare zap with the built-in zip on some sample lists."""
    samples = [
        ([0, 1, 2, 3], [5, 6, 7, 8]),
        (['a', 'b'], [1, 2]),
        ([], []),
    ]

    for a, b in samples:
        pairs = zap(a, b)

        # zip returns an iterator, so list is needed to compare the results.
        print(f"{a} and {b} -> {pairs}, same as zip: {pairs == list(zip(a, b))}")


if __name__ == "__main__":
    main()
