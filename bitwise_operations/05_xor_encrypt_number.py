# Assignment
# The bitwise exclusive or (xor) provides an easy way to encrypt numbers. Take a
# bit pattern, called the mask, and apply it to a number using xor to get the
# encrypted number. Someone who does not know the mask cannot tell what the
# original number was. Encrypt a number, then decrypt it with the same mask.
#
# Solution

MASK = 42

number = 34

encrypted = number ^ MASK

# Applying the same mask twice flips the same bits back.
decrypted = encrypted ^ MASK

print(f"Number:    {number} -> {number:08b}")
print(f"Mask:      {MASK} -> {MASK:08b}")
print(f"Encrypted: {encrypted} -> {encrypted:08b}")
print(f"Decrypted: {decrypted} -> {decrypted:08b}")
