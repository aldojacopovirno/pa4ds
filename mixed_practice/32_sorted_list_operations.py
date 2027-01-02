# Assignment
# Ask the user for a number n and then for a list of n integers. Write a function
# that sorts the list in place, without using the Python sorting functions. Then
# write three functions that exploit the sorted order: one that searches for a
# number x and returns its index, or False if x is missing, one that inserts x in
# the right position, and one that deletes x, leaving the list unchanged if x is
# missing. None of them may sort the list again. Ask the user for x and display
# the result of each function.
#
# Solution

def insertion_sort(numbers: list[int]) -> list[int]:
    """Sort the list in place and return it."""
    # The items before position i are already sorted.
    for i in range(1, len(numbers)):
        current = numbers[i]
        j = i - 1

        # Shift the larger items one place to the right, to make room for current.
        while j >= 0 and numbers[j] > current:
            numbers[j + 1] = numbers[j]
            j -= 1

        numbers[j + 1] = current

    return numbers


# No type hint for the result, which is an integer or the value False.
def binary_search(numbers: list[int], x: int):
    """Return an index of x in the sorted list, or False if x is missing."""
    left = 0
    right = len(numbers) - 1

    # Each step compares x with the middle item and discards half of the list.
    while left <= right:
        middle = (left + right) // 2

        if numbers[middle] == x:
            return middle
        elif numbers[middle] < x:
            left = middle + 1
        else:
            right = middle - 1

    return False


def sorted_insert(numbers: list[int], x: int) -> list[int]:
    """Insert x into the sorted list, in place, and return the list."""
    # This is a single step of insertion sort: only x may be out of place.
    numbers.append(x)
    j = len(numbers) - 2

    while j >= 0 and numbers[j] > x:
        numbers[j + 1] = numbers[j]
        j -= 1

    numbers[j + 1] = x
    return numbers


def sorted_delete(numbers: list[int], x: int) -> list[int]:
    """Delete one occurrence of x from the sorted list, if any, and return the list."""
    index = binary_search(numbers, x)

    # Python considers 0 == False to be True, so "if index:" would ignore an x
    # found at position 0. "is not False" tells the two values apart.
    if index is not False:
        # Removing an item does not change the order of the others.
        numbers.pop(index)

    return numbers


def read_integer(prompt: str) -> int:
    """Ask for an integer until the input is valid."""
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("That is not an integer.")


def main() -> None:
    """Read the list and x, then display the result of each function."""
    n = read_integer("How many integers? ")
    while n < 0:
        print("The count must be non-negative.")
        n = read_integer("How many integers? ")

    numbers = []
    for position in range(1, n + 1):
        numbers.append(read_integer(f"Integer {position}: "))

    print(f"Sorted list: {insertion_sort(numbers)}")

    x = read_integer("Integer x to search, insert, and delete: ")
    index = binary_search(numbers, x)

    if index is False:
        print(f"{x} is not in the list.")
    else:
        print(f"{x} is at index {index}.")

    print(f"After inserting {x}: {sorted_insert(numbers, x)}")
    print(f"After deleting {x}: {sorted_delete(numbers, x)}")


if __name__ == "__main__":
    main()
