# Assignment
# Model a simple library. The base class Item has an identifier, a title, a year,
# and an availability, which is True at the beginning. It can display itself, and
# its method loan_period() returns the number of days of a loan: 14. Create two
# subclasses: Book, with an author and a loan period of 30 days, and DVD, with a
# duration in minutes and a loan period of 7 days. Then create a class Library,
# with the methods add_item(), borrow(), and give_back(). Borrowing an item that
# does not exist or that is already on loan displays an error; otherwise it
# displays the loan period. Add a method items_by_decade(), which returns a
# dictionary from each decade to the titles published in it, and a recursive
# method that counts the available items without using loops, sum(), or len().
#
# Solution

class Item:
    def __init__(self, item_id: str, title: str, year: int):
        self.item_id = item_id
        self.title = title
        self.year = year
        self.available = True

    def __str__(self) -> str:
        status = "available" if self.available else "on loan"
        return f"[{self.item_id}] {self.title} ({self.year}), {status}"

    def loan_period(self) -> int:
        """Return the number of days the item can be borrowed."""
        return 14


class Book(Item):
    def __init__(self, item_id: str, title: str, year: int, author: str):
        super().__init__(item_id, title, year)
        self.author = author

    # Extend the text of the base class instead of writing it again.
    def __str__(self) -> str:
        return f"{super().__str__()}, by {self.author}"

    def loan_period(self) -> int:
        return 30


class DVD(Item):
    def __init__(self, item_id: str, title: str, year: int, duration: int):
        super().__init__(item_id, title, year)
        self.duration = duration

    def __str__(self) -> str:
        return f"{super().__str__()}, {self.duration} minutes"

    def loan_period(self) -> int:
        return 7


class Library:
    def __init__(self):
        # The identifier is the key, so an item is found without a search.
        self.items: dict[str, Item] = {}

    def add_item(self, item: Item) -> None:
        """Add the item to the library."""
        self.items[item.item_id] = item

    def borrow(self, item_id: str) -> None:
        """Mark the item as on loan and display its loan period."""
        if item_id not in self.items:
            print(f"Error: item {item_id} does not exist.")
            return

        item = self.items[item_id]
        if not item.available:
            print(f"Error: item {item_id} is already on loan.")
            return

        item.available = False

        # Library does not check the kind of item: each class has its own period.
        print(f"{item.title} borrowed for {item.loan_period()} days.")

    def give_back(self, item_id: str) -> None:
        """Mark the item as available again."""
        if item_id not in self.items:
            print(f"Error: item {item_id} does not exist.")
            return

        self.items[item_id].available = True

    def items_by_decade(self) -> dict[int, list[str]]:
        """Return a dictionary from each decade to the titles published in it."""
        decades: dict[int, list[str]] = {}

        for item in self.items.values():
            # Integer division drops the last digit of the year: 1994 gives 1990.
            decade = item.year // 10 * 10
            decades.setdefault(decade, []).append(item.title)

        return decades

    # items holds the items still to be counted; the first call starts from all
    # the items of the library.
    def count_available(self, items=None) -> int:
        """Return the number of available items, using recursion."""
        if items is None:
            items = list(self.items.values())

        # Base case: there is nothing left to count.
        if items == []:
            return 0

        # Count the first item, then let the next call handle the shorter rest.
        first = 1 if items[0].available else 0
        return first + self.count_available(items[1:])


def main() -> None:
    """Show loans, returns, and reports on a small library."""
    library = Library()
    library.add_item(Book("B1", "Pride and Prejudice", 1813, "Jane Austen"))
    library.add_item(Book("B2", "The Name of the Rose", 1980, "Umberto Eco"))
    library.add_item(DVD("D1", "Blade Runner", 1982, 117))
    library.add_item(DVD("D2", "The Matrix", 1999, 136))
    library.add_item(Item("M1", "Map of Europe", 1995))

    library.borrow("B2")
    library.borrow("D1")
    library.borrow("M1")
    library.borrow("B2")  # Rejected: already on loan.
    library.borrow("X9")  # Rejected: it does not exist.
    library.give_back("D1")

    print("Catalog:")
    for item in library.items.values():
        print(item)

    print(f"Titles by decade: {library.items_by_decade()}")
    print(f"Available items: {library.count_available()}")


if __name__ == "__main__":
    main()
