# Assignment
# Create a Circle class that stores a positive radius. Add an area() method and
# a perimeter() method, and display both for a circle with radius 7.
#
# Solution

from math import pi


class Circle:
    def __init__(self, radius: float):
        if radius <= 0:
            raise ValueError("The radius must be positive.")
        self.radius = radius

    def __repr__(self) -> str:
        return f"Circle({self.radius})"

    def area(self) -> float:
        """Return the area of the circle, pi * r**2."""
        return pi * self.radius ** 2

    def perimeter(self) -> float:
        """Return the circumference of the circle, 2 * pi * r."""
        return 2 * pi * self.radius


circle = Circle(7)
print(f"{circle} area: {circle.area():.2f}")
print(f"{circle} perimeter: {circle.perimeter():.2f}")
