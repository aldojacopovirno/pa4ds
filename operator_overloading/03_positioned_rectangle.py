# Assignment
# A Rectangle now also has a position: its bottom-left corner, given as a Point,
# besides a positive width and height. Add to this class operators to test for
# equality of rectangles: two rectangles are equal if they have exactly the
# same shape, wherever they are placed and even if one is rotated. Also add the
# greater-than and smaller-than operators: a rectangle is smaller than another
# rectangle if it has a smaller surface area. Test the new operators on
# rectangles in different positions.
#
# Solution

class Point:
    def __init__(self, x: float = 0, y: float = 0):
        self.x = x
        self.y = y

    def __repr__(self) -> str:
        return f"Point({self.x}, {self.y})"


class Rectangle:
    def __init__(self, corner: Point, width: int, height: int):
        if width <= 0 or height <= 0:
            raise ValueError("Width and height must be positive.")

        self.corner = corner
        self.width = width
        self.height = height

    def __repr__(self) -> str:
        return f"Rectangle({self.corner}, {self.width}, {self.height})"

    def surface(self) -> int:
        """Return the surface area of the rectangle."""
        return self.width * self.height

    def __eq__(self, other: object) -> bool:
        """Return True if both rectangles have the same shape."""
        if not isinstance(other, Rectangle):
            return NotImplemented

        # The corner is never compared: moving a rectangle keeps its shape.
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


at_origin = Rectangle(Point(0, 0), 2, 3)
moved = Rectangle(Point(1, 1), 2, 3)
moved_rotated = Rectangle(Point(5, -2), 3, 2)
medium = Rectangle(Point(1, 1), 3, 4)
square = Rectangle(Point(-4, 0), 5, 5)

print(f"{at_origin} == {moved}: {at_origin == moved}")
print(f"{at_origin} == {moved_rotated}: {at_origin == moved_rotated}")
print(f"{at_origin} < {medium}: {at_origin < medium}")
print(f"{square} > {medium}: {square > medium}")
print(f"{square} == {medium}: {square == medium}")
