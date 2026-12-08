# Assignment
# A Rectangle and a Square can be considered shapes. There are different kinds
# of shapes, which are defined differently, but they all have an area and a
# circumference. Define an interface class Shape, with the abstract methods
# area() and circumference(), so that Shape itself cannot be instantiated.
# Make Rectangle a subclass of Shape and Square a subclass of Rectangle (a
# subsubclass of Shape), both placed with a top-left corner as in the previous
# exercise. Also define a class Circle, with a center and a radius, derived from
# Shape. Finally, put one shape of each kind in a list and display the area and
# circumference of each of them with the same loop.
#
# Solution

from abc import ABC, abstractmethod
from math import pi


class Shape(ABC):
    # An abstract method has no body: every subclass must provide its own,
    # otherwise the subclass cannot be instantiated either.
    @abstractmethod
    def area(self) -> float:
        """Return the area of the shape."""

    @abstractmethod
    def circumference(self) -> float:
        """Return the length of the border of the shape."""


class Rectangle(Shape):
    def __init__(self, x: float, y: float, w: float, h: float):
        self.x = x
        self.y = y
        self.w = w
        self.h = h

    def __repr__(self) -> str:
        return f"Rectangle(({self.x}, {self.y}), w={self.w}, h={self.h})"

    def area(self) -> float:
        return self.w * self.h

    def circumference(self) -> float:
        return 2 * (self.w + self.h)


class Square(Rectangle):
    def __init__(self, x: float, y: float, side: float):
        super().__init__(x, y, side, side)

    # Only the display changes: area and circumference are inherited.
    def __repr__(self) -> str:
        return f"Square(({self.x}, {self.y}), side={self.w})"


class Circle(Shape):
    def __init__(self, x: float, y: float, r: float):
        self.x = x
        self.y = y
        self.r = r

    def __repr__(self) -> str:
        return f"Circle(({self.x}, {self.y}), r={self.r})"

    def area(self) -> float:
        return pi * self.r ** 2

    def circumference(self) -> float:
        return 2 * pi * self.r


shapes = [Rectangle(0, 0, 4, 5), Square(1, 1, 4), Circle(0, 0, 3)]

# The loop does not need to know which kind of shape it is handling: each
# object answers with its own version of the method.
for shape in shapes:
    print(f"{shape}: area {shape.area():.2f}, "
          f"circumference {shape.circumference():.2f}")

try:
    Shape()
except TypeError as error:
    print(f"Error: {error}")
