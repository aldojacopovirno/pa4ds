# Assignment
# Read positive integers from the user until -1 is entered, rejecting any input
# that is not a positive integer. Then write four functions that work on the
# list: the sum of its even numbers, the count of its prime numbers (with a
# separate function that tests if a number is prime), a copy of the list without
# duplicates, and its maximum value, found without using max(). Display the
# result of each function, and handle an empty list.
#
# Solution

SENTINEL = -1


def sum_even(numbers: list[int]) -> int:
    """Return the sum of the even numbers in the list."""
    total = 0

    for number in numbers:
        if number % 2 == 0:
            total += number

    return total


def is_prime(number: int) -> bool:
    """Return True if the number is prime."""
    if number < 2:
        return False

    # If number = a * b, the smaller factor is at most the square root of
    # number, so there is no need to try any divisor beyond it.
    divisor = 2
    while divisor * divisor <= number:
        if number % divisor == 0:
            return False
        divisor += 1

    return True


def count_primes(numbers: list[int]) -> int:
    """Return how many numbers in the list are prime."""
    count = 0

    for number in numbers:
        if is_prime(number):
            count += 1

    return count


def remove_duplicates(numbers: list[int]) -> list[int]:
    """Return a new list with the first occurrence of each number."""
    # list(set(numbers)) is shorter, but a set does not keep the original order.
    unique_numbers: list[int] = []

    for number in numbers:
        if number not in unique_numbers:
            unique_numbers.append(number)

    return unique_numbers


def find_maximum(numbers: list[int]) -> int:
    """Return the largest number of a nonempty list."""
    # Start from a value of the list: starting from 0 would be wrong for a list
    # that contains only negative numbers.
    maximum = numbers[0]

    for number in numbers[1:]:
        if number > maximum:
            maximum = number

    return maximum


def main() -> None:
    """Read the numbers and display the result of each function."""
    # The list is created before the loop, so that it keeps all the numbers.
    numbers: list[int] = []

    while True:
        try:
            number = int(input("Enter a positive integer (-1 to stop): "))
        except ValueError:
            print("That is not an integer.")
            continue

        if number == SENTINEL:
            break

        if number <= 0:
            print("The integer must be positive.")
        else:
            numbers.append(number)

    if len(numbers) == 0:
        print("The list is empty.")
    else:
        print(f"Numbers: {numbers}")
        print(f"Sum of even numbers: {sum_even(numbers)}")
        print(f"Count of prime numbers: {count_primes(numbers)}")
        print(f"Without duplicates: {remove_duplicates(numbers)}")
        print(f"Maximum: {find_maximum(numbers)}")


if __name__ == "__main__":
    main()
