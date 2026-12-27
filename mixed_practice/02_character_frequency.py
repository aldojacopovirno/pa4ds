# Assignment
# Ask the user for a nonempty string of lowercase letters and count how many
# times each character occurs, storing the counts in a dictionary. Solve the
# problem twice, with an iterative function and with a recursive one, and check
# that both give the same result.
#
# Solution

def count_iteratively(text: str) -> dict[str, int]:
    """Return the frequency of each character, using a loop."""
    counts: dict[str, int] = {}

    for character in text:
        # setdefault adds the character with a count of 0 only if it is missing.
        counts.setdefault(character, 0)
        counts[character] += 1

    return counts


# index is the position of the next character to count; counts is the dictionary
# shared by all the calls. The first call creates it: a default value of {}
# would be created only once, and would keep the counts of earlier calls.
def count_recursively(text: str, index: int = 0, counts=None) -> dict[str, int]:
    """Return the frequency of each character, using recursion."""
    if counts is None:
        counts = {}

    # Base case: every character has been counted.
    if index == len(text):
        return counts

    counts.setdefault(text[index], 0)
    counts[text[index]] += 1

    # Each call handles one character, so index moves toward the base case.
    return count_recursively(text, index + 1, counts)


def main() -> None:
    """Ask for a string and compare the two solutions."""
    text = input("Enter a string of lowercase letters: ")

    iterative_counts = count_iteratively(text)
    recursive_counts = count_recursively(text)

    print(f"Iterative: {iterative_counts}")
    print(f"Recursive: {recursive_counts}")
    print(f"Same result: {iterative_counts == recursive_counts}")


if __name__ == "__main__":
    main()
