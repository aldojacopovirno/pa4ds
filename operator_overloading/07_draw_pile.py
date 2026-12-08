# Assignment
# Use the Card class of the previous exercise (cards compare by rank). Create a
# Drawpile class. A Drawpile consists of a sequence of cards that form a pile:
# the top card has the lowest index and the bottom card the highest index.
# Implement the __len__() and __getitem__() methods. Create an add() method that
# adds a card at the bottom of the pile, and a draw() method that removes the
# top card from the pile and returns it. Test the class.
#
# Solution

class Card:
    SUITS = ["Hearts", "Spades", "Clubs", "Diamonds"]

    # Number cards rank as their own value; face cards continue from 11.
    RANKS = {2: 2, 3: 3, 4: 4, 5: 5, 6: 6, 7: 7, 8: 8, 9: 9, 10: 10,
             "Jack": 11, "Queen": 12, "King": 13, "Ace": 14}

    # value is either a number or a name, e.g. 10 or "Jack".
    def __init__(self, suit: str, value):
        if suit not in self.SUITS:
            raise ValueError(f"Invalid suit: {suit!r}")
        if value not in self.RANKS:
            raise ValueError(f"Invalid value: {value!r}")

        self.suit = suit
        self.value = value

    def __repr__(self) -> str:
        return f"{self.value} of {self.suit}"

    def rank(self) -> int:
        """Return the rank used to compare cards, from 2 to 14."""
        return self.RANKS[self.value]

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Card):
            return NotImplemented
        return self.rank() == other.rank()

    def __lt__(self, other: object) -> bool:
        if not isinstance(other, Card):
            return NotImplemented
        return self.rank() < other.rank()

    def __le__(self, other: object) -> bool:
        if not isinstance(other, Card):
            return NotImplemented
        return self.rank() <= other.rank()

    def __gt__(self, other: object) -> bool:
        if not isinstance(other, Card):
            return NotImplemented
        return self.rank() > other.rank()

    def __ge__(self, other: object) -> bool:
        if not isinstance(other, Card):
            return NotImplemented
        return self.rank() >= other.rank()


class Drawpile:
    # cards is an optional list, listed from the top of the pile to the bottom.
    def __init__(self, cards=None):
        # Copy the list, so that drawing does not empty the caller's list.
        self.cards = [] if cards is None else list(cards)

    def __repr__(self) -> str:
        return f"Drawpile({self.cards})"

    def __len__(self) -> int:
        """Return the number of cards in the pile."""
        return len(self.cards)

    def __getitem__(self, index: int) -> Card:
        """Return the card at index, where index 0 is the top card."""
        return self.cards[index]

    def add(self, card: Card) -> None:
        """Put the card at the bottom of the pile."""
        if not isinstance(card, Card):
            raise TypeError("Only cards can be added to a draw pile.")
        self.cards.append(card)

    def draw(self) -> Card:
        """Remove the top card from the pile and return it."""
        if len(self.cards) == 0:
            raise IndexError("Cannot draw from an empty draw pile.")
        return self.cards.pop(0)


pile = Drawpile([Card("Hearts", 10), Card("Diamonds", 9), Card("Spades", "Ace")])
print(f"Start:        {pile}")
print(f"Cards: {len(pile)}, top: {pile[0]}, bottom: {pile[-1]}")

pile.add(Card("Clubs", 2))
print(f"After add:    {pile}")

drawn = pile.draw()
print(f"Drawn card:   {drawn}")
print(f"After draw:   {pile}")
print(f"Cards: {len(pile)}, top: {pile[0]}, bottom: {pile[-1]}")
