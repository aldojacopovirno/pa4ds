# Assignment
# A Caesar cipher replaces each character with the one a fixed number of
# positions away in the alphabet, e.g. with a left shift of 3, D becomes A and E
# becomes B. Use the 128 ASCII characters as the alphabet: a shift that goes past
# one end continues from the other. Create a Caesar class with a direction (left
# or right) and an amount of at most 10 positions. Its method encrypt() takes the
# name of a text file and writes the encrypted content to encrypted.txt. Encrypt
# secret_message.txt, then check that the opposite shift restores the original.
#
# Solution

from pathlib import Path

FOLDER = Path(__file__).parent
SOURCE_FILENAME = FOLDER / 'secret_message.txt'
OUTPUT_FILENAME = FOLDER / 'encrypted.txt'

ALPHABET_SIZE = 128
MAX_AMOUNT = 10


class Caesar:
    def __init__(self, direction: str, amount: int):
        if direction not in ('left', 'right'):
            raise ValueError("direction must be 'left' or 'right'.")
        if not 0 <= amount <= MAX_AMOUNT:
            raise ValueError(f"amount must be between 0 and {MAX_AMOUNT}.")

        self.direction = direction
        self.amount = amount

    def __repr__(self) -> str:
        return f"Caesar({self.direction!r}, {self.amount})"

    def shift_text(self, text: str) -> str:
        """Return the text with every character shifted."""
        # A left shift is a right shift by a negative amount.
        shift = self.amount if self.direction == 'right' else -self.amount

        # % brings every result back between 0 and 127, even a negative one:
        # in Python, -1 % 128 is 127.
        return ''.join(chr((ord(character) + shift) % ALPHABET_SIZE) for character in text)

    def encrypt(self, filename: Path) -> None:
        """Encrypt the content of the file and write it to encrypted.txt."""
        # A shift can turn a letter into a line-ending character. newline=''
        # stops Python from converting line endings, which would damage the text.
        with open(filename, encoding='ascii', newline='') as source_file:
            text = source_file.read()

        with open(OUTPUT_FILENAME, 'w', encoding='ascii', newline='') as output_file:
            output_file.write(self.shift_text(text))


def main() -> None:
    """Encrypt the secret message and check that it can be restored."""
    cipher = Caesar('right', 3)
    cipher.encrypt(SOURCE_FILENAME)

    with open(SOURCE_FILENAME, encoding='ascii', newline='') as file:
        original = file.read()

    with open(OUTPUT_FILENAME, encoding='ascii', newline='') as file:
        encrypted = file.read()

    # The same amount in the opposite direction undoes the encryption.
    decrypted = Caesar('left', 3).shift_text(encrypted)

    # !r shows control characters as visible escape sequences.
    print(f"Cipher: {cipher}")
    print(f"Encrypted text: {encrypted!r}")
    print(f"Decrypted text:\n{decrypted}")
    print(f"Same as the original: {decrypted == original}")


if __name__ == "__main__":
    main()
