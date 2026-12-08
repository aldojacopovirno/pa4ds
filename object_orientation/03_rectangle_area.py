# Assignment
# Create a Rectangle class that stores its top-left corner as an (x, y) tuple,
# together with its width and height. Add an area() method and display the area
# of a sample rectangle.
#
# Solution

class Rectangle:
    def __init__(self, corner: tuple, width: float, height: float):
        self.corner = corner
        self.width = width
        self.height = height

    def __repr__(self) -> str:
        return f"Rectangle({self.corner}, {self.width}, {self.height})"

    def area(self) -> float:
        """Return the area of the rectangle."""
        # The position does not affect the area: only the sides matter.
        return self.width * self.height


solid = Rectangle((0, 5), 2, 5)
print(f"{solid} has area {solid.area()}")
