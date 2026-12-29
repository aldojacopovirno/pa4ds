# Assignment
# Write a function order_alt() that takes a list of integers and returns a new
# list, whose first part contains the even numbers in ascending order and whose
# second part contains the odd numbers in descending order. Read the integers from
# the user until -1 is entered, and display the original list and the ordered one.
#
# Solution

SENTINEL = -1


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

    # sort() orders each list in place; reverse=True gives descending order.
    even.sort()
    odd.sort(reverse=True)

    return even + odd


def main() -> None:
    """Read the numbers and display them before and after the ordering."""
    numbers = read_numbers()

    print(f"Original list: {numbers}")
    print(f"Ordered list: {order_alt(numbers)}")


if __name__ == "__main__":
    main()
