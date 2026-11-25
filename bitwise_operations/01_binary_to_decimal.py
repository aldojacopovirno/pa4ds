# Assignment
# Calculate the decimal number represented by a binary string of 8 ones and
# zeroes.
#
# Solution

def binary_to_decimal(bits: str) -> int:
    """Return the value of a string of ones and zeroes."""
    total = 0
    place_value = 1

    # Read from the rightmost bit, which has the smallest place value.
    for bit in bits[::-1]:
        if bit == "1":
            total += place_value

        # Each position to the left is worth twice as much.
        place_value *= 2

    return total


binary_string = "00101010"
print(f"Binary: {binary_string} -> Decimal: {binary_to_decimal(binary_string)}")
