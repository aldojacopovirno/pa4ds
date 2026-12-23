# Assignment
# Represent a set with a plain list, without using the Python set type or a
# class. Write a function for each operation: add() adds an element, unless it is
# already in the set, remove() removes an element, without raising an error if it
# is missing, contains() checks if an element is in the set, and size() returns
# the number of elements. The functions union() and intersection() take two sets
# and return a new one, without duplicates and without changing the original
# sets. Display the result of each function.
#
# Solution

def contains(set_data: list, element) -> bool:
    """Return True if the element is in the set."""
    return element in set_data


def add(set_data: list, element) -> None:
    """Add the element to the set, unless it is already there."""
    # append changes the list received from the caller, so nothing is returned.
    if not contains(set_data, element):
        set_data.append(element)


def remove(set_data: list, element) -> None:
    """Remove the element from the set, if it is there."""
    # The remove method of lists raises ValueError if the element is missing.
    if contains(set_data, element):
        set_data.remove(element)


def size(set_data: list) -> int:
    """Return the number of elements in the set."""
    # Each element is stored only once, so the length of the list is enough.
    return len(set_data)


def union(set_data1: list, set_data2: list) -> list:
    """Return a new set with the elements that are in at least one set."""
    result: list = []

    # set_data1 + set_data2 alone would repeat the common elements, while add
    # skips those already in the result.
    for element in set_data1 + set_data2:
        add(result, element)

    return result


def intersection(set_data1: list, set_data2: list) -> list:
    """Return a new set with the elements that are in both sets."""
    return [element for element in set_data1 if contains(set_data2, element)]


def main() -> None:
    """Show each operation on two sample sets."""
    a: list[int] = []
    for number in [1, 2, 3, 4, 4]:
        add(a, number)

    b: list[int] = []
    for number in [3, 4, 5]:
        add(b, number)

    print(f"a = {a}, size {size(a)}")
    print(f"b = {b}, size {size(b)}")

    add(a, 10)
    print(f"After adding 10: {a}, contains 10: {contains(a, 10)}")

    remove(a, 10)
    print(f"After removing 10: {a}, contains 10: {contains(a, 10)}")

    # 10 is no longer in the set: removing it again has no effect.
    remove(a, 10)
    print(f"After removing 10 again: {a}")

    print(f"Union: {union(a, b)}")
    print(f"Intersection: {intersection(a, b)}")
    print(f"Original sets: {a} and {b}")


if __name__ == "__main__":
    main()
