# Assignment
# Create a version of the Rectangle class, with a top-left corner Point, a width,
# and a height, that is safe: both width and height must always be positive,
# also when they are changed after the rectangle was created. Use screen
# coordinates, where y grows downwards. Add methods that calculate the surface
# area and the circumference, and a method that returns the bottom-right corner
# as a Point. Finally, add a method that gets a second Rectangle and returns the
# overlapping area of the two rectangles as a new Rectangle, or None if they do
# not overlap.
#
# Solution

class Point:
    def __init__(self, x: float, y: float):
        self.x = x
        self.y = y

    def __repr__(self) -> str:
        return f"Point({self.x}, {self.y})"


class Rectangle:
    def __init__(self, top_left: Point, width: float, height: float):
        self.top_left = top_left

        # These assignments already go through the setters below, so the
        # check is written once and also protects later changes.
        self.width = width
        self.height = height

    def __repr__(self) -> str:
        return f"Rectangle({self.top_left}, {self.width}, {self.height})"

    # A property looks like an attribute, but reading or assigning it calls a
    # method. The value itself is kept in _width, by convention a private name.
    @property
    def width(self) -> float:
        return self._width

    @width.setter
    def width(self, value: float) -> None:
        if value <= 0:
            raise ValueError("The width must be positive.")
        self._width = value

    @property
    def height(self) -> float:
        return self._height

    @height.setter
    def height(self, value: float) -> None:
        if value <= 0:
            raise ValueError("The height must be positive.")
        self._height = value

    def surface(self) -> float:
        """Return the surface area of the rectangle."""
        return self.width * self.height

    def circumference(self) -> float:
        """Return the length of the border of the rectangle."""
        return 2 * (self.width + self.height)

    def bottom_right(self) -> Point:
        """Return the bottom-right corner as a new Point."""
        return Point(self.top_left.x + self.width, self.top_left.y + self.height)

    def overlap(self, other: "Rectangle"):
        """Return the overlapping area as a new Rectangle, or None."""
        self_corner = self.bottom_right()
        other_corner = other.bottom_right()

        # The overlap starts at the larger left and top edges and ends at the
        # smaller right and bottom edges.
        left = max(self.top_left.x, other.top_left.x)
        top = max(self.top_left.y, other.top_left.y)
        right = min(self_corner.x, other_corner.x)
        bottom = min(self_corner.y, other_corner.y)

        # Rectangles that are apart, or only touch, share no area.
        if right <= left or bottom <= top:
            return None

        return Rectangle(Point(left, top), right - left, bottom - top)


solid = Rectangle(Point(0, 0), 5, 10)
other = Rectangle(Point(3, 7), 4, 6)
far = Rectangle(Point(20, 20), 2, 2)

print(f"Rectangle: {solid}")
print(f"Surface: {solid.surface()}, circumference: {solid.circumference()}")
print(f"Bottom-right corner: {solid.bottom_right()}")

print(f"Overlap with {other}: {solid.overlap(other)}")
print(f"Overlap with {far}: {solid.overlap(far)}")

# The setter also rejects a wrong value assigned after creation.
try:
    solid.width = -3
except ValueError as error:
    print(f"Error: {error}")
