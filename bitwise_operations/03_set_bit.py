# Assignment
# An easy way to create a bit pattern with only one bit set is to start with the
# number 1 and use the shift-left operator to move that bit as far to the left as
# needed. Take a number and set the bit with index 7 (i.e., the eighth bit from
# the right) to 1.
#
# Solution

BIT_INDEX = 7

number = 42

# Shifting 1 by seven positions gives 10000000.
mask = 1 << BIT_INDEX

# Bitwise or sets the masked bit and leaves all other bits unchanged.
result = number | mask

print(f"Number: {number} -> {number:08b}")
print(f"Mask:   {mask} -> {mask:08b}")
print(f"Result: {result} -> {result:08b}")
