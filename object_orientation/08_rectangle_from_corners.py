# Assignment
# Create a different version of the Rectangle class: instead of the top-left
# corner, width, and height, it gets the top-left corner and the bottom-right
# corner, both as Point objects. Use screen coordinates, where y grows downwards,
# so the bottom-right corner must have a larger x and a larger y than the
# top-left one. Add methods that return the width, the height, and the area.
#
# Solution

class Point:
    def __init__(self, x: float, y: float):
        self.x = x
        self.y = y

    def __repr__(self) -> str:
        return f"Point({self.x}, {self.y})"


class Rectangle:
    def __init__(self, top_left: Point, bottom_right: Point):
        # Equal coordinates would give a flat rectangle with no area.
        if bottom_right.x <= top_left.x or bottom_right.y <= top_left.y:
            raise ValueError("The bottom-right corner must be right of and below the top-left one.")

        self.top_left = top_left
        self.bottom_right = bottom_right

    def __repr__(self) -> str:
        return f"Rectangle({self.top_left}, {self.bottom_right})"

    # Width and height are computed from the corners, not stored, so they can
    # never disagree with them.
    def width(self) -> float:
        """Return the horizontal side of the rectangle."""
        return self.bottom_right.x - self.top_left.x

    def height(self) -> float:
        """Return the vertical side of the rectangle."""
        return self.bottom_right.y - self.top_left.y

    def area(self) -> float:
        """Return the area of the rectangle."""
        return self.width() * self.height()


solid = Rectangle(Point(0, 3), Point(4, 5))
print(f"Rectangle: {solid}")
print(f"Width: {solid.width()}, height: {solid.height()}, area: {solid.area()}")

try:
    Rectangle(Point(0, 3), Point(0, 5))
except ValueError as error:
    print(f"Error: {error}")
