# Assignment
# An easy way to create a bit pattern of only ones, except for a zero in the
# intended spot, is to start with the number 1, use the shift-left operator to
# move that bit as far to the left as needed, and then invert the pattern with
# the bitwise not. Take a number and set the bit with index 3 (i.e., the fourth
# bit from the right) to 0.
#
# Solution

BIT_INDEX = 3
BYTE_MASK = 0xFF  # Keeps only the lowest eight bits.

number = 42

# ~ inverts every bit; the result is limited to one byte, giving 11110111.
mask = ~(1 << BIT_INDEX) & BYTE_MASK

# Bitwise and clears the zero position and leaves all other bits unchanged.
result = number & mask

print(f"Number: {number} -> {number:08b}")
print(f"Mask:   {mask} -> {mask:08b}")
print(f"Result: {result} -> {result:08b}")
