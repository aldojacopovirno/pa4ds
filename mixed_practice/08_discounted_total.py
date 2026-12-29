# Assignment
# Write a function that receives a list of item codes and returns the total
# amount spent. Items with an odd code are on offer at 3 for the price of 2
# (i.e. for every 3 items bought, only 2 are paid for). Assume that the price of
# an item is 3 times its code, e.g. if the code is 110, the price is 330.
# Display the result for some lists.
#
# Solution

def amount_spent(codes: list[int]) -> int:
    """Return the total amount spent after applying the 3-for-2 offer."""
    frequency: dict[int, int] = {}

    for code in codes:
        frequency[code] = frequency.get(code, 0) + 1

    spent = 0

    for code, quantity in frequency.items():
        price = code * 3

        # For odd codes, every complete group of 3 includes 1 free item.
        if code % 2 != 0:
            quantity -= quantity // 3

        spent += price * quantity

    return spent


def main() -> None:
    """Display the total amount spent for some sample baskets."""
    for codes in [[1, 1, 1, 2, 2, 2], [1, 1, 1, 1, 3, 3, 3], []]:
        print(f"Codes: {codes} -> Total spent: {amount_spent(codes)}")


if __name__ == "__main__":
    main()
