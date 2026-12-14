# Assignment
# Create an iterator class that generates the squares of all the integers
# between 1 and 10. Add a method that resets the iterator, so that the same
# object can be used in a second loop, and show what happens when you loop over
# it again without resetting it.
#
# Solution

class Squares:
    def __init__(self, start: int, end: int):
        self.start = start
        self.end = end

        # The position changes at every step, while start is kept for reset().
        self.current = start

    def __iter__(self) -> "Squares":
        return self

    def __next__(self) -> int:
        # StopIteration is the signal that ends a for loop.
        if self.current > self.end:
            raise StopIteration

        square = self.current ** 2
        self.current += 1
        return square

    def reset(self) -> None:
        """Go back to the first integer."""
        self.current = self.start


squares = Squares(1, 10)

print("Squares of the integers between 1 and 10:")
for square in squares:
    print(square, end=" ")
print()

# The iterator is now exhausted: it stays at the end until it is reset.
print(f"Without a reset: {list(squares)}")

squares.reset()
print(f"After a reset: {list(squares)}")
