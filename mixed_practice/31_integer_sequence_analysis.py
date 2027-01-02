# Assignment
# Read a sequence of integers from the user, one at a time, until -1 is entered.
# Then write three functions: the length of the longest run of consecutive items
# that is strictly increasing or strictly decreasing, the maximum sum of a run of
# consecutive items (with at least one item), and the median. The median is the
# middle value of the sorted sequence or, if the length is even, the mean of the
# two middle values. Display the results, and handle an empty sequence.
#
# Solution

SENTINEL = -1


def longest_monotonic_run(sequence: list[int]) -> int:
    """Return the length of the longest increasing or decreasing run."""
    # A single item is a run of length 1, both increasing and decreasing.
    longest = 1
    increasing = 1
    decreasing = 1

    for i in range(1, len(sequence)):
        # Growing extends the increasing run and interrupts the decreasing one,
        # and the other way around. Two equal items interrupt both.
        if sequence[i] > sequence[i - 1]:
            increasing += 1
            decreasing = 1
        elif sequence[i] < sequence[i - 1]:
            decreasing += 1
            increasing = 1
        else:
            increasing = 1
            decreasing = 1

        longest = max(longest, increasing, decreasing)

    return longest


def maximum_run_sum(sequence: list[int]) -> int:
    """Return the largest sum of consecutive items of a nonempty sequence."""
    # current is the best sum of a run that ends at the current item, while best
    # is the largest sum found so far, wherever its run ends.
    current = sequence[0]
    best = sequence[0]

    for number in sequence[1:]:
        # Either extend the previous run or start a new one from this number,
        # which is better when the previous sum is negative.
        current = max(current + number, number)
        best = max(best, current)

    return best


def median(sequence: list[int]) -> float:
    """Return the median of a nonempty sequence."""
    # sorted returns a new list, so the original order is not lost.
    ordered = sorted(sequence)
    middle = len(ordered) // 2

    if len(ordered) % 2 != 0:
        return ordered[middle]

    # With an even length, the two middle items are at middle - 1 and middle.
    return (ordered[middle - 1] + ordered[middle]) / 2


def main() -> None:
    """Read the sequence and display the result of each function."""
    sequence: list[int] = []

    while True:
        try:
            number = int(input("Enter an integer (-1 to stop): "))
        except ValueError:
            print("That is not an integer.")
            continue

        if number == SENTINEL:
            break

        sequence.append(number)

    if len(sequence) == 0:
        print("The sequence is empty.")
    else:
        print(f"Sequence: {sequence}")
        print(f"Longest increasing or decreasing run: {longest_monotonic_run(sequence)}")
        print(f"Maximum sum of consecutive items: {maximum_run_sum(sequence)}")
        print(f"Median: {median(sequence)}")


if __name__ == "__main__":
    main()
