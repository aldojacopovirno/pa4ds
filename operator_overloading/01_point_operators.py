# Assignment
# A Point class stores the coordinates x and y of a point in the plane, and
# already supports + to add two points coordinate by coordinate. Overload the
# operators -, *, and / so that they also work coordinate by coordinate on two
# points, == so that two points are equal when both coordinates are equal, and
# < so that a point is smaller than another one when both of its coordinates
# are smaller. Test the new operators.
#
# Solution

class Point:
    def __init__(self, x: float = 0, y: float = 0):
        self.x = x
        self.y = y

    def __repr__(self) -> str:
        return f"Point({self.x}, {self.y})"

    # Each operator returns NotImplemented for anything that is not a Point, so
    # Python reports a clear TypeError instead of a missing attribute.
    def __add__(self, other: object) -> "Point":
        if not isinstance(other, Point):
            return NotImplemented
        return Point(self.x + other.x, self.y + other.y)

    def __sub__(self, other: object) -> "Point":
        if not isinstance(other, Point):
            return NotImplemented
        return Point(self.x - other.x, self.y - other.y)

    def __mul__(self, other: object) -> "Point":
        if not isinstance(other, Point):
            return NotImplemented
        return Point(self.x * other.x, self.y * other.y)

    def __truediv__(self, other: object) -> "Point":
        # / is __truediv__; // would be __floordiv__.
        if not isinstance(other, Point):
            return NotImplemented
        return Point(self.x / other.x, self.y / other.y)

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Point):
            return NotImplemented
        return self.x == other.x and self.y == other.y

    def __lt__(self, other: object) -> bool:
        if not isinstance(other, Point):
            return NotImplemented
        return self.x < other.x and self.y < other.y


p = Point(10, 20)
q = Point(2, 4)

print(f"{p} + {q} = {p + q}")
print(f"{p} - {q} = {p - q}")
print(f"{p} * {q} = {p * q}")
print(f"{p} / {q} = {p / q}")
print(f"{p} == {Point(10, 20)}: {p == Point(10, 20)}")
print(f"{q} < {p}: {q < p}")

# Only one coordinate is smaller, so neither point is smaller than the other.
r = Point(1, 30)
print(f"{r} < {p}: {r < p}")
print(f"{p} < {r}: {p < r}")
