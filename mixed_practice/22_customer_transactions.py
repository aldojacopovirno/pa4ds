# Assignment
# A company records the transactions of its customers. Read them from the user,
# one per line, in the format "date customer_id amount", until END is entered, and
# store them all. Then group the transactions by customer, in a dictionary from
# each customer to the list of the amounts spent. Use the dictionary to display
# the total amount spent by each customer and the customer who has spent the most
# (any of them, in case of a tie). Finally, write a recursive function that
# calculates the total amount of all the transactions.
#
# Solution

STOP = 'END'


def read_transactions() -> list[tuple[str, str, float]]:
    """Ask for transactions until the stop word, and return the valid ones."""
    transactions: list[tuple[str, str, float]] = []
    print(f"Enter one transaction per line: date customer_id amount ({STOP} to stop)")

    while True:
        line = input().strip()

        if line == STOP:
            return transactions

        # Both a wrong number of fields and a non-numeric amount raise ValueError.
        try:
            date, customer_id, amount = line.split()
            transactions.append((date, customer_id, float(amount)))
        except ValueError:
            print("Invalid transaction. Format: date customer_id amount")


def group_by_customer(transactions: list[tuple[str, str, float]]) -> dict[str, list[float]]:
    """Return a dictionary from each customer to the list of their amounts."""
    groups: dict[str, list[float]] = {}

    for _, customer_id, amount in transactions:
        # The first transaction of a customer creates their empty list.
        groups.setdefault(customer_id, []).append(amount)

    return groups


def recursive_total(amounts: list[float]) -> float:
    """Return the sum of the amounts, using recursion."""
    # Base case: 0 leaves a sum unchanged, so it is the total of an empty list.
    if len(amounts) == 0:
        return 0.0

    # The slice is one item shorter, so the calls move toward the empty list.
    return amounts[0] + recursive_total(amounts[1:])


def main() -> None:
    """Read the transactions and display the totals."""
    transactions = read_transactions()

    if len(transactions) == 0:
        print("No transactions entered.")
    else:
        groups = group_by_customer(transactions)
        totals: dict[str, float] = {}

        for customer_id, amounts in groups.items():
            totals[customer_id] = sum(amounts)

        print("Total by customer:")
        for customer_id, total in totals.items():
            print(f"{customer_id}: {total:.2f}")

        # The key function makes max compare the totals instead of the identifiers.
        top_customer = max(totals, key=lambda customer_id: totals[customer_id])
        print(f"Top customer: {top_customer} ({totals[top_customer]:.2f})")

        # Join the lists of all the customers into a single one.
        all_amounts: list[float] = []
        for amounts in groups.values():
            all_amounts += amounts

        print(f"Total of all transactions: {recursive_total(all_amounts):.2f}")


if __name__ == "__main__":
    main()
