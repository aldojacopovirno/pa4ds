# Assignment
# A pair (w, z) of natural numbers dominates a pair (x, y) if w >= x and z >= y, and
# at least one of the two inequalities is strict. A pair is maximal in a set of
# pairs if no other pair of the set dominates it. Write a recursive function
# maximalpairs() that takes a set of pairs and returns the set of all its maximal
# pairs, e.g. {(1, 0), (0, 3), (1, 2)} becomes {(1, 2), (0, 3)}. Display the result
# for some sets.
#
# Solution

def dominates(p: tuple[int, int], q: tuple[int, int]) -> bool:
    """Return True if p dominates q."""
    # If both inequalities hold and the pairs differ, at least one is strict.
    return p[0] >= q[0] and p[1] >= q[1] and p != q


def maximalpairs(setpairs: set[tuple[int, int]]) -> set[tuple[int, int]]:
    """Return the maximal pairs of the set, using recursion."""
    # Base case: an empty set has no maximal pairs.
    if len(setpairs) == 0:
        return set()

    # pop removes an item from the set: a copy leaves the original unchanged.
    rest = set(setpairs)
    pair = rest.pop()
    maximals = maximalpairs(rest)

    # Comparing pair with the maximal pairs is enough: if any pair of rest
    # dominates it, then a maximal one does too.
    for other in maximals:
        if dominates(other, pair):
            return maximals

    # pair is maximal, so the pairs that it dominates no longer are.
    return {pair} | {other for other in maximals if not dominates(pair, other)}


def main() -> None:
    """Display the maximal pairs of some sample sets."""
    samples = [
        {(1, 0), (0, 3), (1, 2)},
        {(1, 4), (0, 3), (1, 2)},
        {(0, 2), (1, 1), (2, 0)},
        set(),
    ]

    # Sets have no order: sorted returns a list that is easier to read.
    for pairs in samples:
        print(f"{sorted(pairs)} -> maximal: {sorted(maximalpairs(pairs))}")


if __name__ == "__main__":
    main()
