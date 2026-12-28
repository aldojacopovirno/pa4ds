# Assignment
# Implement a CustomSet class that behaves like a set, storing its elements in a
# list without using the Python set type. It is created with an optional list of
# elements, whose duplicates are ignored. Add methods to add an element, remove
# an element, and check if the set contains an element. Adding an element that is
# already there, or removing one that is missing, displays a message and leaves
# the set unchanged. Also add the methods intersect() and union(), which take
# another CustomSet and return a new one.
#
# Solution

class CustomSet:
    # elements is an optional list. A default value of [] would be created only
    # once, and all the sets created without elements would share it.
    def __init__(self, elements=None):
        self.elements = []

        if elements is not None:
            for element in elements:
                # Checking here keeps duplicates out from the very beginning.
                if element not in self.elements:
                    self.elements.append(element)

    def __repr__(self) -> str:
        return f"CustomSet({self.elements})"

    def contains(self, element) -> bool:
        """Return True if the element is in the set."""
        return element in self.elements

    def add_element(self, element) -> None:
        """Add the element, unless it is already in the set."""
        if self.contains(element):
            print(f"{element} is already in the set.")
        else:
            self.elements.append(element)

    def remove_element(self, element) -> None:
        """Remove the element, if it is in the set."""
        if self.contains(element):
            self.elements.remove(element)
        else:
            print(f"{element} is not in the set.")

    def intersect(self, other: "CustomSet") -> "CustomSet":
        """Return a new set with the elements that are in both sets."""
        return CustomSet([element for element in self.elements if other.contains(element)])

    def union(self, other: "CustomSet") -> "CustomSet":
        """Return a new set with the elements that are in at least one set."""
        # The constructor drops the elements that occur in both lists.
        return CustomSet(self.elements + other.elements)


def main() -> None:
    """Show the methods of CustomSet on two sample sets."""
    a = CustomSet([1, 2, 3, 4, 5, 5])
    b = CustomSet([4, 5, 6, 7, 8])
    print(f"a = {a}")
    print(f"b = {b}")

    a.add_element(10)
    print(f"After adding 10: {a}, contains 10: {a.contains(10)}")
    a.add_element(10)

    a.remove_element(10)
    print(f"After removing 10: {a}, contains 10: {a.contains(10)}")
    a.remove_element(10)

    print(f"Union: {a.union(b)}")
    print(f"Intersection: {a.intersect(b)}")


if __name__ == "__main__":
    main()
