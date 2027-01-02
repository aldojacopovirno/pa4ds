# Assignment
# Write a function sqr() that approximates the positive square root of a number
# n > 0 with a given precision epsilon > 0, using the following algorithm:
#   1. Set a = n and b = 1.
#   2. Set r to the arithmetic mean of a and b.
#   3. Set s = a * b / r, which is their harmonic mean.
#   4. If r - s < epsilon, display n and s, and stop.
#   5. Set a = r and b = s, and go back to step 2.
# Then build a list of 5 integers and call sqr() on each of them, with
# epsilon = 10 ** -i, where i is the position of the integer in the list.
#
# Solution

def sqr(n: float, epsilon: float) -> None:
    """Display an approximation of the square root of n."""
    a, b = float(n), 1.0

    while True:
        r = (a + b) / 2
        s = (a * b) / r

        # r * s is always equal to n, so the square root is between s and r: when
        # they are closer than epsilon, the error of s is smaller than epsilon.
        if r - s < epsilon:
            print(f"n: {n}, epsilon: {epsilon}, square root: {s}")
            break

        # The two means are closer to each other than a and b were.
        a, b = r, s


def main() -> None:
    """Display the square roots of some integers, with increasing precision."""
    items = [2, 9, 16, 50, 144]

    for i, n in enumerate(items):
        sqr(n, 10 ** -i)


if __name__ == "__main__":
    main()
