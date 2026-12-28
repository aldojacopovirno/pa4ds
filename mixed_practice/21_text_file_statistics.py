# Assignment
# Ask the user for the name of a text file and read it. If the file does not
# exist, handle the exception and ask again. Display the number of lines, words,
# and characters in the file, all its distinct words in alphabetical order, and
# the most frequent word with its count. Ignore letter case and the punctuation
# around the words.
#
# Solution

from string import punctuation


def read_text() -> str:
    """Ask for a file name until the file exists, and return its content."""
    while True:
        # Relative paths start from the folder where the program is run, e.g.
        # text_files/rose_speech.txt from the root of the repository.
        filename = input("File name: ")

        try:
            with open(filename, encoding='utf-8') as file:
                return file.read()
        except FileNotFoundError:
            print("The file does not exist.")


def extract_words(text: str) -> list[str]:
    """Return the words in lowercase, without the punctuation around them."""
    words: list[str] = []

    for item in text.lower().split():
        # strip works only on the edges: "rose," becomes "rose", while the
        # apostrophe of "what's" stays.
        word = item.strip(punctuation)

        # An isolated symbol, e.g. a dash, leaves an empty string: skip it.
        if word != '':
            words.append(word)

    return words


def count_words(words: list[str]) -> dict[str, int]:
    """Return a dictionary from each word to its frequency."""
    word_counts: dict[str, int] = {}

    for word in words:
        word_counts[word] = word_counts.get(word, 0) + 1

    return word_counts


def main() -> None:
    """Read a text file and display its statistics."""
    text = read_text()
    words = extract_words(text)
    word_counts = count_words(words)

    print(f"Lines: {len(text.splitlines())}")
    print(f"Words: {len(words)}")
    print(f"Characters: {len(text)}")

    if len(words) == 0:
        print("The file contains no words.")
    else:
        # sorted returns a new list; the sort method would return None instead.
        print(f"Distinct words: {', '.join(sorted(word_counts))}")

        # key=word_counts.get compares the words by their count. If several words
        # have the same count, max returns the first one found in the file.
        most_frequent = max(word_counts, key=word_counts.get)
        print(f"Most frequent word: '{most_frequent}' ({word_counts[most_frequent]} times)")


if __name__ == "__main__":
    main()
