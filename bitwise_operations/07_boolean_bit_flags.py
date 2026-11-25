# Assignment
# An integer can store booleans: each bit represents True or False, and bits are
# numbered from the rightmost one, which has number 0. Write a function that gets
# an integer, a boolean, and a bit number. If the boolean is True, it sets that
# bit to 1; otherwise it clears the bit to 0. It returns the new integer. Also
# write a function that returns True if a given bit is set to 1, and False
# otherwise. To test them, write a function that displays the bits of a number,
# using the function that reads the bit values.
#
# Solution

def set_bit(number: int, value: bool, index: int) -> int:
    """Return the number with the bit at index set or cleared."""
    mask = 1 << index

    if value:
        return number | mask

    # The inverted mask has a zero only at the chosen position.
    return number & ~mask


def get_bit(number: int, index: int) -> bool:
    """Return True if the bit at index is 1."""
    return (number & (1 << index)) != 0


def display_bits(number: int, num_bits: int = 8) -> None:
    """Print the lowest bits of the number, from left to right."""
    # Count indexes downwards so that bit 0 is printed last.
    bits = "".join(
        "1" if get_bit(number, i) else "0"
        for i in range(num_bits - 1, -1, -1)
    )
    print(f"{number:3} -> {bits}")


flags = 42
display_bits(flags)

flags = set_bit(flags, True, 0)
display_bits(flags)

flags = set_bit(flags, False, 3)
display_bits(flags)

print(f"Bit 0 is set: {get_bit(flags, 0)}")
print(f"Bit 3 is set: {get_bit(flags, 3)}")
