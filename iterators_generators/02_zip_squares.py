# Assignment
# Create a zip object that produces tuples of two items: the first item is an
# integer, which runs from 1 to 10, and the second item is the square of that
# integer. Display each pair.
#
# Solution

numbers = range(1, 11)

# The generator expression calculates each square only when zip asks for it.
pairs = zip(numbers, (number ** 2 for number in numbers))

for number, square in pairs:
    print(f"{number} squared is {square}")
