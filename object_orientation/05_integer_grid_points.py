# Assignment
# Using a Point class with coordinates x and y, create a list of all the points
# with integer coordinates, with both their x and y coordinates ranging from 0
# to 3. Display how many points there are and the list itself.
#
# Solution

COORDINATE_MAX = 3


class Point:
    def __init__(self, x: int, y: int):
        self.x = x
        self.y = y

    def __repr__(self) -> str:
        return f"Point({self.x}, {self.y})"


points = []

# The outer loop fixes x; the inner loop pairs it with every possible y.
for x in range(COORDINATE_MAX + 1):
    for y in range(COORDINATE_MAX + 1):
        points.append(Point(x, y))

# Four values for x times four values for y gives 16 points.
print(f"Number of points: {len(points)}")
print(points)
