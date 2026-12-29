# Assignment
# Write a function nequals1() that takes a list and returns a new list, whose i-th
# element is the number of elements of the first list equal to its i-th element,
# e.g. ['a', 'b', 'a', 'c', 'a', 'b'] becomes [3, 2, 3, 1, 3, 2]. Do not use a list
# comprehension. Then write an equivalent function nequals2() that uses one.
# Display the results for some lists.
#
# Solution

def nequals1(items: list) -> list[int]:
    """Return how many times each element occurs in the list, using a loop."""
    result: list[int] = []

    for item in items:
        result.append(items.count(item))

    return result


def nequals2(items: list) -> list[int]:
    """Return how many times each element occurs, using a list comprehension."""
    # The expression before "for" is what the loop above passes to append.
    return [items.count(item) for item in items]


def main() -> None:
    """Display the results of the two functions for some sample lists."""
    for items in [['a', 'b', 'a', 'c', 'a', 'b'], [7, 7, 7], ['x'], []]:
        print(f"{items} -> loop: {nequals1(items)}, comprehension: {nequals2(items)}")


if __name__ == "__main__":
    main()
