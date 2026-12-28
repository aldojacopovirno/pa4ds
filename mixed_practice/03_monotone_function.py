# Assignment
# Let f be a function from integers to integers, defined on a finite domain and
# represented as a list of pairs (x, f(x)). Write a function that returns True
# if and only if f is strictly increasing. Test it with
# [(11, 12), (4, 5), (5, 6), (6, 7)] and [(11, 2), (4, 5), (6, 7), (6, 7)].
#
# Solution

def monotone(pairs: list[tuple[int, int]]) -> bool:
    """Return True if the function represented by pairs is strictly increasing."""
    # set removes duplicate pairs before sorting by the domain value x.
    ordered = sorted(set(pairs), key=lambda pair: pair[0])

    # Each value f(x) must be strictly greater than the previous one.
    for i in range(1, len(ordered)):
        if ordered[i][1] <= ordered[i - 1][1]:
            return False

    return True


def main() -> None:
    """Test whether some sample functions are strictly increasing."""
    samples = [
        [(11, 12), (4, 5), (5, 6), (6, 7)],
        [(11, 2), (4, 5), (6, 7), (6, 7)],
        [(3, 8)],
        [],
    ]

    for pairs in samples:
        print(f"{pairs} -> strictly increasing: {monotone(pairs)}")


if __name__ == "__main__":
    main()
