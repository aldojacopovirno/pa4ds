# Assignment
# Write a function order_alt() that takes a list of integers and returns a new
# list, whose first part contains the even numbers in ascending order and whose
# second part contains the odd numbers in descending order. Read the integers from
# the user until -1 is entered, and display the original list and the ordered one.
#
# Solution

SENTINEL = -1


# key is a function that returns the value to compare for each item. By default,
# it returns the item itself.
def insertion_sort(items: list, key=lambda item: item) -> None:
    """Sort the list in place by the key of its items."""
    # The items before position i are already sorted.
    for i in range(1, len(items)):
        current = items[i]
        j = i - 1

        # Shift the larger items one place to the right, to make room for current.
        while j >= 0 and key(items[j]) > key(current):
            items[j + 1] = items[j]
            j -= 1

        items[j + 1] = current


def read_numbers() -> list[int]:
    """Ask for integers until the sentinel, and return them."""
    numbers: list[int] = []

    while True:
        try:
            number = int(input(f"Enter an integer ({SENTINEL} to stop): "))
        except ValueError:
            print("That is not an integer.")
            continue

        if number == SENTINEL:
            return numbers

        numbers.append(number)


def order_alt(numbers: list[int]) -> list[int]:
    """Return the even numbers ascending, then the odd numbers descending."""
    even: list[int] = []
    odd: list[int] = []

    # In Python, number % 2 is 0 or 1 even if the number is negative.
    for number in numbers:
        if number % 2 == 0:
            even.append(number)
        else:
            odd.append(number)

    insertion_sort(even)

    # Changing the sign reverses the order: the largest number has the lowest key.
    insertion_sort(odd, key=lambda number: -number)

    return even + odd


def main() -> None:
    """Read the numbers and display them before and after the ordering."""
    numbers = read_numbers()

    print(f"Original list: {numbers}")
    print(f"Ordered list: {order_alt(numbers)}")


if __name__ == "__main__":
    main()
