# Assignment
# Implement a FruitBasket class that holds pieces of fruit, possibly several of
# the same kind. Store them in a dictionary, with the name of the fruit as key
# and the quantity as value; any name is a valid fruit. Implement __add__() to
# add one piece of fruit to the basket and __sub__() to remove one, both
# returning a new basket, and __iadd__() and __isub__() to do the same in place
# (+= and -=). Removing a fruit that is not in the basket changes nothing.
# Implement __contains__() to check if a kind of fruit is in the basket,
# __getitem__() to get the quantity of a fruit (0 if it is missing),
# __setitem__() to set the quantity of a fruit at once, and __len__() to count
# the different kinds of fruit. When no piece of a fruit remains in the basket,
# remove its key.
#
# Solution

class FruitBasket:
    # fruits is an optional dictionary from fruit names to quantities.
    def __init__(self, fruits=None):
        # Copy the dictionary, so that changing the basket leaves the caller's alone.
        self.fruits = {} if fruits is None else dict(fruits)

    def __repr__(self) -> str:
        return f"FruitBasket({self.fruits})"

    def __add__(self, fruit: str) -> "FruitBasket":
        """Return a new basket with one more piece of the fruit."""
        # Reuse += on a copy, so the adding rule is written only once.
        new_basket = FruitBasket(self.fruits)
        new_basket += fruit
        return new_basket

    def __iadd__(self, fruit: str) -> "FruitBasket":
        """Add one piece of the fruit to this basket."""
        self.fruits[fruit] = self.fruits.get(fruit, 0) + 1

        # += assigns the returned object to the name on the left: return self.
        return self

    def __sub__(self, fruit: str) -> "FruitBasket":
        """Return a new basket with one piece of the fruit less."""
        new_basket = FruitBasket(self.fruits)
        new_basket -= fruit
        return new_basket

    def __isub__(self, fruit: str) -> "FruitBasket":
        """Remove one piece of the fruit from this basket, if there is one."""
        if fruit in self.fruits:
            self.fruits[fruit] -= 1

            # A fruit with no pieces left must not stay in the dictionary.
            if self.fruits[fruit] == 0:
                del self.fruits[fruit]

        return self

    def __contains__(self, fruit: str) -> bool:
        """Return True if at least one piece of the fruit is in the basket."""
        return fruit in self.fruits

    def __getitem__(self, fruit: str) -> int:
        """Return the quantity of the fruit, which is 0 if it is missing."""
        return self.fruits.get(fruit, 0)

    def __setitem__(self, fruit: str, quantity: int) -> None:
        """Set the quantity of the fruit, replacing the previous one."""
        if quantity > 0:
            self.fruits[fruit] = quantity
        elif fruit in self.fruits:
            # A quantity of zero (or less) empties the basket of that fruit.
            del self.fruits[fruit]

    def __len__(self) -> int:
        """Return the number of different kinds of fruit."""
        return len(self.fruits)


basket = FruitBasket({"apple": 2, "banana": 3})
print(f"Start:            {basket}, kinds: {len(basket)}")

# + builds a new basket and leaves the original one unchanged.
bigger = basket + "orange"
print(f"basket + orange:  {bigger}")
print(f"Original basket:  {basket}")

basket += "orange"
print(f"After += orange:  {basket}, oranges: {basket['orange']}")

basket -= "orange"
print(f"After -= orange:  {basket}, 'orange' in basket: {'orange' in basket}")

smaller = basket - "apple"
print(f"basket - apple:   {smaller}")

basket["cherry"] = 10
print(f"Set 10 cherries:  {basket}, kinds: {len(basket)}")

basket["banana"] = 0
print(f"Set 0 bananas:    {basket}, bananas: {basket['banana']}")

basket -= "kiwi"
print(f"After -= kiwi:    {basket}")
