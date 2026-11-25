# Assignment
# Ask for an input file, which must exist, and an output file, which must not
# exist. Then ask whether to compress or decompress. Compression writes the input
# file, compressed with the half-byte method of the previous exercises, to the
# output file. Decompression assumes that the input was compressed that way and
# writes the decompressed result. Compressing and then decompressing a file must
# give back the original file.
#
# Solution

from pathlib import Path

# The fourteen most common English letters are numbered from 1 to 14.
COMMON_LETTERS = 'etaoinshrdlcum'
SPACE_CODE = 15
ESCAPE_CODE = 0

CHARACTER_CODES = {letter: code for code, letter in enumerate(COMMON_LETTERS, start=1)}
CHARACTER_CODES[' '] = SPACE_CODE

# The reverse dictionary goes from each code back to its character.
CODE_CHARACTERS = {code: letter for code, letter in enumerate(COMMON_LETTERS, start=1)}
CODE_CHARACTERS[SPACE_CODE] = ' '

# latin-1 maps each byte value 0-255 to exactly one character, so any file can be
# read as text and written back unchanged.
ENCODING = 'latin-1'


def compress_text(text: str) -> bytes:
    """Return the text packed into bytes, using half-bytes for common characters."""
    # Collect the half-bytes (values 0-15) first, and pair them afterwards.
    half_bytes: list[int] = []

    for character in text:
        if character in CHARACTER_CODES:
            half_bytes.append(CHARACTER_CODES[character])
        else:
            code = ord(character)
            if code > 255:
                raise ValueError(f"Character does not fit in one byte: {character!r}")

            # A zero announces that the next two half-bytes hold a full byte.
            half_bytes.append(ESCAPE_CODE)
            # >> 4 keeps the high four bits; & 0x0F keeps the low four bits.
            half_bytes.append(code >> 4)
            half_bytes.append(code & 0x0F)

    # Bytes need pairs: pad an odd count with one zero at the end.
    if len(half_bytes) % 2 != 0:
        half_bytes.append(ESCAPE_CODE)

    packed = bytearray()
    for i in range(0, len(half_bytes), 2):
        # << 4 moves the first value to the high half (the same as times 16),
        # and | places the second value in the low half.
        packed.append((half_bytes[i] << 4) | half_bytes[i + 1])

    return bytes(packed)


def decompress_bytes(data: bytes) -> str:
    """Return the original text from bytes produced by the compression method."""
    # Split every byte back into its high and low half-bytes.
    half_bytes: list[int] = []
    for byte in data:
        half_bytes.append(byte >> 4)
        half_bytes.append(byte & 0x0F)

    characters: list[str] = []
    i = 0

    # i advances by one or three positions, so a while loop is needed.
    while i < len(half_bytes):
        code = half_bytes[i]

        if code != ESCAPE_CODE:
            characters.append(CODE_CHARACTERS[code])
            i += 1
        else:
            # A zero without two following values is only the final padding.
            if i + 2 >= len(half_bytes):
                break

            # Rebuild the full byte, even if it was split across two bytes.
            full_byte = (half_bytes[i + 1] << 4) | half_bytes[i + 2]
            characters.append(chr(full_byte))
            i += 3

    return ''.join(characters)


# Relative paths start from the folder where the program is run.
input_filename = Path(input("Input file: "))
output_filename = Path(input("Output file: "))

# Check both files before asking anything else, so nothing gets overwritten.
if not input_filename.is_file():
    print("Error: input file does not exist.")
elif output_filename.exists():
    print("Error: output file already exists.")
else:
    choice = input("Type 'compress' or 'decompress': ")

    if choice == 'compress':
        # newline='' stops Python from converting line endings.
        with open(input_filename, encoding=ENCODING, newline='') as input_file:
            text = input_file.read()

        with open(output_filename, 'wb') as output_file:
            output_file.write(compress_text(text))

        print("Compression completed.")
    elif choice == 'decompress':
        with open(input_filename, 'rb') as input_file:
            data = input_file.read()

        with open(output_filename, 'w', encoding=ENCODING, newline='') as output_file:
            output_file.write(decompress_bytes(data))

        print("Decompression completed.")
    else:
        print("Invalid choice.")
