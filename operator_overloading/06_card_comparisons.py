# Assignment
# A playing card consists of a suit ("Hearts", "Spades", "Clubs", "Diamonds")
# and a value (2, 3, 4, 5, 6, 7, 8, 9, 10, "Jack", "Queen", "King", "Ace").
# Implement a Card class. Two cards are equal when they have an equal rank, even
# if their suits differ, and the other comparisons (<, <=, >, >=) also use the
# ranks, in the order given above: 2 is the lowest and the Ace the highest. Test
# the class.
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

    # Each comparison returns NotImplemented for anything that is not a Card,
    # so Python can report the mistake instead of comparing nonsense.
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


ten_hearts = Card("Hearts", 10)
ten_diamonds = Card("Diamonds", 10)
nine_spades = Card("Spades", 9)
ace_clubs = Card("Clubs", "Ace")

# Equal ranks make equal cards, whatever the suit.
print(f"{ten_hearts} == {ten_diamonds}: {ten_hearts == ten_diamonds}")
print(f"{ten_hearts} != {nine_spades}: {ten_hearts != nine_spades}")
print(f"{ten_hearts} > {nine_spades}: {ten_hearts > nine_spades}")
print(f"{ten_hearts} < {ace_clubs}: {ten_hearts < ace_clubs}")
print(f"{ten_hearts} <= {ten_diamonds}: {ten_hearts <= ten_diamonds}")
print(f"{nine_spades} >= {ace_clubs}: {nine_spades >= ace_clubs}")

# sorted() only needs <, which the class now provides.
print(f"Sorted: {sorted([ace_clubs, ten_hearts, nine_spades])}")
