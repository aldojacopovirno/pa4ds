# Assignment
# Create a Point class with coordinates x and y. Add a translate() method that
# moves the point by dx along x and dy along y, a distance_from_origin() method,
# and a distance() method that returns the distance from another Point. Create
# two points, translate one of them, and display both distances.
#
# Solution

class Point:
    def __init__(self, x: float, y: float):
        self.x = x
        self.y = y

    def __repr__(self) -> str:
        return f"Point({self.x}, {self.y})"

    def translate(self, dx: float, dy: float) -> None:
        """Move the point by dx along x and dy along y."""
        # The point changes in place, so nothing is returned, as with list.sort().
        self.x += dx
        self.y += dy

    def distance_from_origin(self) -> float:
        """Return the distance between the point and (0, 0)."""
        return (self.x ** 2 + self.y ** 2) ** 0.5

    def distance(self, other: "Point") -> float:
        """Return the distance between this point and another one."""
        return ((self.x - other.x) ** 2 + (self.y - other.y) ** 2) ** 0.5


point_one = Point(1, 1)
point_two = Point(6, 13)

point_one.translate(2, 3)
print(f"Translated point: {point_one}")
print(f"Distance from origin: {point_one.distance_from_origin()}")
print(f"Distance from {point_two}: {point_one.distance(point_two)}")
