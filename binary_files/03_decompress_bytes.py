# Assignment
# Write a decompression program for the bytes produced by the compression method
# of the previous exercise: the letters "etaoinshrdlcum" are stored as half-bytes
# 1 to 14, the space as 15, and any other character as a zero half-byte followed
# by its full byte. Decompress a sample and display the bytes and the text.
#
# Solution

# The fourteen most common English letters are numbered from 1 to 14.
COMMON_LETTERS = 'etaoinshrdlcum'
SPACE_CODE = 15
ESCAPE_CODE = 0

# The reverse dictionary goes from each code back to its character.
CODE_CHARACTERS = {code: letter for code, letter in enumerate(COMMON_LETTERS, start=1)}
CODE_CHARACTERS[SPACE_CODE] = ' '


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


# This sample is the compressed form of 'Hello, World!'.
compressed = b'\x04\x81\xbb@,\xf0WI\xba\x02\x10'
text = decompress_bytes(compressed)

print(f"Compressed bytes: {compressed}")
print(f"Decompressed text: {text}")
