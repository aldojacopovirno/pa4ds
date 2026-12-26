# Assignment
# Analyze the frequency of the words in a text file, whose path is given as a
# command-line argument, e.g. text_files/rose_speech.txt. Read the file line by
# line, so that a large file does not have to fit in memory, convert the text to
# lowercase, and remove the punctuation. Store the frequency of each word in a
# dictionary, leaving out the stop words, i.e. common words such as "the" and "a"
# that add little to the analysis. Show a menu that lets the user display the
# frequency of a word, sort the words by frequency in ascending or descending
# order, and display the N most frequent words.
#
# Solution

import sys
from string import punctuation

STOP_WORDS = ['the', 'a', 'an', 'and']


# key is a function that returns the value to compare for each item, as in the
# Python sorting functions.
def insertion_sort(items: list, key) -> None:
    """Sort the list in place by the key of its items."""
    # The items before position i are already sorted.
    for i in range(1, len(items)):
        current = items[i]
        j = i - 1

        # Shift the larger items one place to the right, to make room for current.
        # Items with the same key are not shifted, so they keep their order.
        while j >= 0 and key(items[j]) > key(current):
            items[j + 1] = items[j]
            j -= 1

        items[j + 1] = current


def count_words(filename: str) -> dict[str, int]:
    """Return a dictionary from each word of the file to its frequency."""
    frequency: dict[str, int] = {}

    with open(filename, encoding='utf-8') as file:
        # The loop keeps only one line at a time in memory.
        for line in file:
            line = line.lower()

            # A space keeps apart the words joined by a symbol: "well-known"
            # becomes "well known". It also splits "what's" into "what" and "s".
            for character in punctuation:
                line = line.replace(character, ' ')

            for word in line.split():
                frequency[word] = frequency.get(word, 0) + 1

    return frequency


def remove_stop_words(frequency: dict[str, int], stop_words: list[str]) -> None:
    """Delete the stop words from the dictionary."""
    for word in stop_words:
        # Deleting a missing key would raise KeyError.
        if word in frequency:
            del frequency[word]


def frequency_of_word(word: str, frequency: dict[str, int]) -> None:
    """Display the frequency of the word."""
    # The keys are in lowercase, so the word must be too.
    word = word.lower()

    if word in frequency:
        print(f"The frequency of '{word}' is {frequency[word]}.")
    else:
        print(f"'{word}' is not in the dictionary.")


def sort_frequency(frequency: dict[str, int], order: str = 'ascending') -> dict[str, int]:
    """Return a new dictionary with the words sorted by frequency."""
    pairs = list(frequency.items())

    # Each pair is (word, count), so pair[1] is the count.
    if order == 'ascending':
        insertion_sort(pairs, key=lambda pair: pair[1])
    elif order == 'descending':
        # With the opposite sign, the largest count becomes the smallest key.
        insertion_sort(pairs, key=lambda pair: -pair[1])
    else:
        raise ValueError("order must be 'ascending' or 'descending'.")

    # A dictionary keeps the order in which its keys are inserted.
    return dict(pairs)


def top_n_frequent(n: int, frequency: dict[str, int]) -> None:
    """Display the n most frequent words."""
    pairs = list(sort_frequency(frequency, 'descending').items())

    # If n is larger than the number of words, the slice takes all of them.
    for word, count in pairs[:n]:
        print(f"{word}: {count}")


def main() -> None:
    """Read the file, then run the operations chosen from the menu."""
    # The first item of sys.argv is the name of the script itself.
    if len(sys.argv) != 2:
        print("Usage: python3 mixed_practice/19_word_frequency_analysis.py <file_path>")
        return

    try:
        frequency = count_words(sys.argv[1])
    except OSError as error:
        print(f"Error: the file cannot be read ({error}).")
        return

    remove_stop_words(frequency, STOP_WORDS)

    while True:
        print("\n1. Display the frequency of a word")
        print("2. Sort the words by frequency")
        print("3. Display the N most frequent words")
        print("4. Exit")

        choice = input("Choose an option: ").strip()

        if choice == '1':
            frequency_of_word(input("Word: ").strip(), frequency)
        elif choice == '2':
            order = input("Order (ascending/descending): ").strip()
            try:
                print(sort_frequency(frequency, order))
            except ValueError as error:
                print(f"Error: {error}")
        elif choice == '3':
            n = input("N: ").strip()
            # isdecimal is False for signs and letters, so int cannot fail.
            if n.isdecimal() and int(n) > 0:
                top_n_frequent(int(n), frequency)
            else:
                print("N must be a positive integer.")
        elif choice == '4':
            print("Goodbye!")
            break
        else:
            print("Invalid option. Please try again.")


if __name__ == "__main__":
    main()
