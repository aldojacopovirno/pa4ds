# Assignment
# A Rectangle class stores a positive width and height. Add operators to test
# for equality of rectangles: two rectangles are equal if they have exactly the
# same shape, so a 5 by 10 rectangle equals a 10 by 5 one (it is only rotated).
# Also add the greater-than and smaller-than operators: a rectangle is smaller
# than another rectangle if it has a smaller surface area. Test the new
# operators, including two rectangles with the same area but different shapes.
#
# Solution

class Rectangle:
    def __init__(self, width: int, height: int):
        if width <= 0 or height <= 0:
            raise ValueError("Width and height must be positive.")

        self.width = width
        self.height = height

    def __repr__(self) -> str:
        return f"Rectangle({self.width}, {self.height})"

    def surface(self) -> int:
        """Return the surface area of the rectangle."""
        return self.width * self.height

    def __eq__(self, other: object) -> bool:
        """Return True if both rectangles have the same shape."""
        # NotImplemented lets Python try the other operand, and finally fall
        # back to comparing identities, instead of crashing on a missing width.
        if not isinstance(other, Rectangle):
            return NotImplemented

        # Comparing the short sides and the long sides ignores rotation.
        return (min(self.width, self.height) == min(other.width, other.height)
                and max(self.width, self.height) == max(other.width, other.height))

    def __lt__(self, other: object) -> bool:
        """Return True if this rectangle has a smaller surface area."""
        if not isinstance(other, Rectangle):
            return NotImplemented
        return self.surface() < other.surface()

    def __gt__(self, other: object) -> bool:
        """Return True if this rectangle has a larger surface area."""
        if not isinstance(other, Rectangle):
            return NotImplemented
        return self.surface() > other.surface()


solid = Rectangle(5, 10)
rotated = Rectangle(10, 5)
small = Rectangle(3, 7)

print(f"{solid} == {rotated}: {solid == rotated}")
print(f"{solid} == {small}: {solid == small}")
print(f"{solid} > {small}: {solid > small}")
print(f"{solid} < {small}: {solid < small}")

# Equality looks at the shape, while < and > look at the area: two different
# shapes with the same area are neither equal, nor smaller, nor greater.
long = Rectangle(2, 6)
square_ish = Rectangle(3, 4)

print(f"{long} == {square_ish}: {long == square_ish}")
print(f"{long} < {square_ish}: {long < square_ish}")
print(f"{long} > {square_ish}: {long > square_ish}")
