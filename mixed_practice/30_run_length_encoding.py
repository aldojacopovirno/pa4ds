# Assignment
# Run-Length Encoding (RLE) is a simple compression technique that replaces each
# run of equal consecutive characters with the character followed by its count,
# e.g. "aaabbc" becomes "a3b2c1". Create an RLE class that takes a string and
# builds the list of its runs as pairs, e.g. [('a', 3), ('b', 2), ('c', 1)]. Its
# method encode() returns the encoded string, frequency() returns a dictionary
# from each character to its total number of occurrences, computed from the runs,
# and most_frequent() uses frequency() to return the most frequent characters, in
# alphabetical order in case of a tie. Also write a recursive function decode()
# that rebuilds the original string from the list of runs. Ask the user for a
# string, display all the results, and check that decoding restores the original.
# Display the frequencies in decreasing order, and the ties in alphabetical order.
#
# Solution

class RLE:
    def __init__(self, string: str):
        self.string = string
        self.runs: list[tuple[str, int]] = []

        for char in string:
            # The same character as in the last run makes that run longer; any
            # other character starts a new run.
            if self.runs and self.runs[-1][0] == char:
                self.runs[-1] = (char, self.runs[-1][1] + 1)
            else:
                self.runs.append((char, 1))

    def __repr__(self) -> str:
        return f"RLE({self.string!r})"

    def encode(self) -> str:
        """Return the encoded string."""
        encoded_string = ''

        for char, count in self.runs:
            encoded_string += char + str(count)

        return encoded_string

    def frequency(self) -> dict[str, int]:
        """Return the occurrences of each character, from the most frequent."""
        counts: dict[str, int] = {}

        # A character can have more than one run, e.g. 'a' in "aabaa".
        for char, count in self.runs:
            counts[char] = counts.get(char, 0) + count

        # The minus sign sorts the counts in descending order, while the
        # characters with the same count stay in alphabetical order.
        return dict(sorted(counts.items(), key=lambda pair: (-pair[1], pair[0])))

    def most_frequent(self) -> list[str]:
        """Return the characters with the highest frequency."""
        counts = self.frequency()

        # max would raise an error on the empty dictionary of an empty string.
        if len(counts) == 0:
            return []

        highest = max(counts.values())
        return [char for char, count in counts.items() if count == highest]


# decode takes the runs and not the encoded string, which is ambiguous if the
# original contains digits, e.g. "1122" is encoded as "1222".
def decode(runs: list[tuple[str, int]]) -> str:
    """Return the original string, using recursion."""
    # Base case: no runs are left, so there is nothing to add.
    if len(runs) == 0:
        return ''

    # Expand the first run, then let the next call handle the shorter rest.
    char, count = runs[0]
    return char * count + decode(runs[1:])


def main() -> None:
    """Ask for a string and display the results of its encoding."""
    string = input("Enter a string to encode: ")
    rle = RLE(string)
    print(f"Runs: {rle.runs}")
    print(f"Encoded string: {rle.encode()}")

    decoded_string = decode(rle.runs)
    print(f"Decoded string: {decoded_string}")
    print(f"Matches the original: {decoded_string == string}")

    print("Character frequencies:")
    for char, count in rle.frequency().items():
        print(f"{char}: {count}")

    print(f"Most frequent: {rle.most_frequent()}")


if __name__ == "__main__":
    main()
