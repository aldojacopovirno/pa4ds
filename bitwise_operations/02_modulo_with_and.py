# Assignment
# The bitwise and is an easy way to take a positive number modulo a power of 2.
# For instance, taking a number modulo 16 is the same as performing the bitwise
# and on the number with 15, which is 00001111. Check that 345 modulo 32 is the
# same as 345 & 31.
#
# Solution

NUMBER = 345
DIVISOR = 32  # Must be a power of 2.

# One less than a power of 2 has all the lower bits set: 31 is 00011111.
mask = DIVISOR - 1

modulo_result = NUMBER % DIVISOR
and_result = NUMBER & mask

print(f"{NUMBER} % {DIVISOR} = {modulo_result}")
print(f"{NUMBER} & {mask} = {and_result}")
print(f"Same result: {modulo_result == and_result}")
