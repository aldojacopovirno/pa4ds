# Assignment
# Let R be the set of the integers between -100 and 100. Define the sets
# A = {x in R | x is a multiple of 5}, B = {x in R | x**2 < 100}, and
# C = {2x + 2 | x in A}. Create the set D of all the tuples (x, y), with x in the
# intersection of A and B and y in the intersection of B and C, such that
# x * y <= 0. Then write a function that takes a set of tuples (x, y) and a
# number n, and returns the set of the products x * y * n. Ask the user for n and
# display the result of the function on D.
#
# Solution

# Set comprehensions follow the mathematical definitions almost word by word.
R = set(range(-100, 101))
A = {x for x in R if x % 5 == 0}
B = {x for x in R if x ** 2 < 100}
C = {2 * x + 2 for x in A}

# & is the intersection (items in both sets), while | would be the union.
D = {(x, y) for x in A & B for y in B & C if x * y <= 0}


def multiply_pairs(pairs: set[tuple[int, int]], n: int) -> set[int]:
    """Return the set of the products x * y * n for each pair (x, y)."""
    # Different pairs can give the same product, which a set keeps only once:
    # the result may have fewer items than pairs.
    return {x * y * n for x, y in pairs}


def main() -> None:
    """Display the sets, then the products for the chosen n."""
    # Sets have no order: sorted returns a list that is easier to read.
    print(f"A & B = {sorted(A & B)}")
    print(f"B & C = {sorted(B & C)}")
    print(f"D = {sorted(D)}")

    try:
        n = int(input("Enter an integer n: "))
    except ValueError:
        print("That is not an integer.")
    else:
        # The else block runs only if no error occurred, so n surely has a value.
        print(f"Products x * y * {n}: {sorted(multiply_pairs(D, n))}")


if __name__ == "__main__":
    main()
