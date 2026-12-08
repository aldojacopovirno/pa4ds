# Assignment
# Add a color to the Point class. The color is an integer between 0 and
# 2**24 - 1, the range of colors in the RGB color model: the red component is
# stored in the most significant byte, the green component in the middle byte,
# and the blue component in the least significant byte. Reject colors outside
# the range, and add methods that return the red, green, and blue components.
#
# Solution

MAX_COLOR = 2 ** 24 - 1  # 0xFFFFFF, i.e. white.
BYTE_MASK = 0xFF  # Keeps only the lowest eight bits.


class Point:
    def __init__(self, x: int, y: int, color: int = 0):
        if not 0 <= color <= MAX_COLOR:
            raise ValueError(f"The color must be between 0 and {MAX_COLOR}.")

        self.x = x
        self.y = y
        self.color = color

    def __repr__(self) -> str:
        # :06X shows the color as six hexadecimal digits, two per component.
        return f"Point({self.x}, {self.y}, #{self.color:06X})"

    def red(self) -> int:
        """Return the red component, from 0 to 255."""
        # Shift the highest byte down to the lowest position.
        return (self.color >> 16) & BYTE_MASK

    def green(self) -> int:
        """Return the green component, from 0 to 255."""
        return (self.color >> 8) & BYTE_MASK

    def blue(self) -> int:
        """Return the blue component, from 0 to 255."""
        # The lowest byte needs no shift.
        return self.color & BYTE_MASK


point = Point(1, 1, 0xFF8000)
print(f"Point: {point}")
print(f"Color as integer: {point.color}")
print(f"Red: {point.red()}, green: {point.green()}, blue: {point.blue()}")

try:
    Point(2, 2, MAX_COLOR + 1)
except ValueError as error:
    print(f"Error: {error}")
