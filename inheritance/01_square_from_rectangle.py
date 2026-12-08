# Assignment
# A Rectangle class is created with the x and y coordinates of its top-left
# corner, a width w, and a height h. It can display itself and calculate its
# area and circumference. Create a Square class, created with the top-left
# corner and the length of a side, that inherits as much as possible from the
# Rectangle class: it should not repeat any of the Rectangle methods.
#
# Solution

class Rectangle:
    def __init__(self, x: float, y: float, w: float, h: float):
        self.x = x
        self.y = y
        self.w = w
        self.h = h

    def __repr__(self) -> str:
        return f"[({self.x}, {self.y}), w={self.w}, h={self.h}]"

    def area(self) -> float:
        """Return the area of the rectangle."""
        return self.w * self.h

    def circumference(self) -> float:
        """Return the length of the border of the rectangle."""
        return 2 * (self.w + self.h)


class Square(Rectangle):
    def __init__(self, x: float, y: float, side: float):
        # A square is a rectangle with equal sides, so the Rectangle
        # constructor does all the work and every method comes for free.
        super().__init__(x, y, side, side)


rectangle = Rectangle(0, 0, 4, 5)
print(f"Rectangle: {rectangle}")
print(f"Area: {rectangle.area()}, circumference: {rectangle.circumference()}")

square = Square(2, 3, 4)
print(f"Square: {square}")
print(f"Area: {square.area()}, circumference: {square.circumference()}")

# A Square object is also a Rectangle object.
print(f"Is the square a Rectangle? {isinstance(square, Rectangle)}")
