# Assignment
# The fourteen most common letters in English are "etaoinshrdlcum". Write a text
# compression program that stores them in half-bytes, which hold values from 0 to
# 15: use 1 to 14 for these letters and 15 for the space, so that two of them fit
# in one byte (16 times the first value, plus the second). Store any other
# character as a zero half-byte followed by a whole byte with the unencoded
# character; that byte may be split across two bytes. Compress a sample string
# and display the original text and the compressed bytes.
#
# Solution

# The fourteen most common English letters are numbered from 1 to 14.
COMMON_LETTERS = 'etaoinshrdlcum'
SPACE_CODE = 15
ESCAPE_CODE = 0

CHARACTER_CODES = {letter: code for code, letter in enumerate(COMMON_LETTERS, start=1)}
CHARACTER_CODES[' '] = SPACE_CODE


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


text = 'Hello, World!'
compressed = compress_text(text)

print(f"Original text: {text}")
print(f"Compressed bytes: {compressed}")
print(f"Size: {len(text)} characters, {len(compressed)} bytes")
