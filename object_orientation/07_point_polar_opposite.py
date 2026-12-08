# Assignment
# Use the colored Point class of the previous exercise. Add a method that
# computes the polar opposite of the point: the polar opposite of a point with
# coordinates (x, y) is a new point with coordinates (-x, -y) and the same color.
# The original point must not change.
#
# Solution

MAX_COLOR = 2 ** 24 - 1  # 0xFFFFFF, i.e. white.


class Point:
    def __init__(self, x: int, y: int, color: int = 0):
        if not 0 <= color <= MAX_COLOR:
            raise ValueError(f"The color must be between 0 and {MAX_COLOR}.")

        self.x = x
        self.y = y
        self.color = color

    def __repr__(self) -> str:
        return f"Point({self.x}, {self.y}, #{self.color:06X})"

    def polar_opposite(self) -> "Point":
        """Return a new point mirrored through the origin, with the same color."""
        return Point(-self.x, -self.y, self.color)


point = Point(5, -6, 0x00FF00)
opposite = point.polar_opposite()

print(f"Point:          {point}")
print(f"Polar opposite: {opposite}")

# Applying the method twice gives back the original coordinates.
print(f"Opposite of the opposite: {opposite.polar_opposite()}")
