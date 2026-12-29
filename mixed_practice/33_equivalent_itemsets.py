# Assignment
# Consider a collection of transactions, where each transaction is a set of
# items. The cover of an itemset X is the list of the transactions that contain
# all the items of X. Two itemsets are equivalent if they have the same cover.
# Write three functions: one that returns the cover of an itemset, one that
# checks if two itemsets are equivalent, and one that returns the longest itemset
# equivalent to a given one. Display the results for some itemsets.
#
# Solution

TRANSACTIONS = [
    {'A', 'B', 'C', 'D', 'E'},
    {'A', 'B', 'D', 'E'},
    {'B', 'C', 'E'},
    {'A', 'B', 'D', 'E'},
    {'B', 'C', 'D'},
]


def cover(itemset: set[str], transactions: list[set[str]]) -> list[set[str]]:
    """Return the transactions that contain all the items of the itemset."""
    # Between sets, <= means "is a subset of".
    return [transaction for transaction in transactions if itemset <= transaction]


def are_equivalent(first: set[str], second: set[str], transactions: list[set[str]]) -> bool:
    """Return True if the two itemsets have the same cover."""
    return cover(first, transactions) == cover(second, transactions)


def longest_equivalent(itemset: set[str], transactions: list[set[str]]) -> set[str]:
    """Return the longest itemset with the same cover as the given one."""
    covering = cover(itemset, transactions)

    # If no transaction contains the itemset, adding items cannot change its
    # cover, which stays empty: the longest itemset takes all the items.
    if len(covering) == 0:
        return itemset.union(*transactions)

    # An item can be added without losing any transaction of the cover only if
    # all of them contain it. The items they share are their intersection.
    return set.intersection(*covering)


def format_itemset(itemset: set[str]) -> str:
    """Return the items in alphabetical order, e.g. {A, B}."""
    # Sets have no order: without sorting, the output could change at every run.
    return "{" + ", ".join(sorted(itemset)) + "}"


def main() -> None:
    """Display the results for some sample itemsets."""
    print("Transactions:")
    for transaction in TRANSACTIONS:
        print(f"  {format_itemset(transaction)}")

    for itemset in [{'A'}, {'C'}, {'C', 'D'}, {'C', 'E'}]:
        longest = longest_equivalent(itemset, TRANSACTIONS)

        print(f"Itemset {format_itemset(itemset)}:")
        print(f"  Cover: {[format_itemset(item) for item in cover(itemset, TRANSACTIONS)]}")
        print(f"  Longest equivalent itemset: {format_itemset(longest)}")
        print(f"  Same cover: {are_equivalent(itemset, longest, TRANSACTIONS)}")

    print(f"Are {{A}} and {{B}} equivalent? {are_equivalent({'A'}, {'B'}, TRANSACTIONS)}")


if __name__ == "__main__":
    main()
