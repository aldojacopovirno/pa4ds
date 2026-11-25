# Assignment
# Encode a string using the bitwise exclusive or (xor) with the pattern 00101010
# as mask, and display the resulting string. Then decode it and display the
# decoded string, which should be the same as the original one.
#
# Solution

MASK = 0b00101010


def xor_text(text: str, mask: int) -> str:
    """Return the text with the mask applied to every character code."""
    return "".join(chr(ord(character) ^ mask) for character in text)


original = "Hello, World!"
encrypted = xor_text(original, MASK)

# The same operation both encodes and decodes.
decrypted = xor_text(encrypted, MASK)

# !r shows control characters, such as newlines, as visible escape sequences.
print(f"Original string:  {original}")
print(f"Encrypted string: {encrypted!r}")
print(f"Decrypted string: {decrypted}")
