# Assignment
# A quaternion is a number a + bi + cj + dk, made of four real values. A
# Quaternion class already supports addition, both with another quaternion and
# with a plain number, which is added to the real part a. Extend the class with
# subtraction. Subtraction works like addition, except that all the pluses are
# replaced by minuses. Note that subtraction is not commutative, so __rsub__()
# cannot simply call __sub__(); implement it too, so that 5 - q also works.
#
# Solution

class Quaternion:
    def __init__(self, a: float, b: float, c: float, d: float):
        self.a, self.b, self.c, self.d = a, b, c, d

    def __repr__(self) -> str:
        return f"({self.a}, {self.b}i, {self.c}j, {self.d}k)"

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Quaternion):
            return NotImplemented
        return (self.a, self.b, self.c, self.d) == (other.a, other.b, other.c, other.d)

    def __add__(self, other: object) -> "Quaternion":
        """Return self + other, where other is a quaternion or a number."""
        if isinstance(other, Quaternion):
            return Quaternion(self.a + other.a, self.b + other.b,
                              self.c + other.c, self.d + other.d)
        if isinstance(other, (int, float)):
            # A plain number only has a real part.
            return Quaternion(self.a + other, self.b, self.c, self.d)
        return NotImplemented

    def __radd__(self, other: object) -> "Quaternion":
        """Return other + self; addition is commutative, so reuse __add__."""
        return self + other

    def __sub__(self, other: object) -> "Quaternion":
        """Return self - other, where other is a quaternion or a number."""
        if isinstance(other, Quaternion):
            return Quaternion(self.a - other.a, self.b - other.b,
                              self.c - other.c, self.d - other.d)
        if isinstance(other, (int, float)):
            return Quaternion(self.a - other, self.b, self.c, self.d)
        return NotImplemented

    def __rsub__(self, other: object) -> "Quaternion":
        """Return other - self, called for a number on the left of the minus."""
        # Python only gets here when other is not a Quaternion: for two
        # quaternions, the left operand's __sub__ already did the work.
        if isinstance(other, (int, float)):
            # The number has no imaginary parts, so they become 0 - b, 0 - c, 0 - d.
            return Quaternion(other - self.a, -self.b, -self.c, -self.d)
        return NotImplemented


p = Quaternion(1, 2, 3, 4)
q = Quaternion(5, 6, 7, 8)

print(f"{p} + {q} = {p + q}")
print(f"{p} - {q} = {p - q}")
print(f"{p} - 5 = {p - 5}")
print(f"5 - {p} = {5 - p}")

# Swapping the operands changes the result: subtraction is not commutative.
print(f"p - 5 == 5 - p: {p - 5 == 5 - p}")
