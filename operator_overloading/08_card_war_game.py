# Assignment
# Using the Card and Drawpile classes of the previous exercises, create two draw
# piles. The first has the 2 of Diamonds, the King of Hearts, and the 7 of Clubs
# (in this order, from the top). The second has the 4 of Hearts, the 3 of Hearts,
# and the 8 of Spades. Let the draw piles play "War!": draw the top card from
# each pile; the highest of the two cards goes to the bottom of its own pile,
# and the other card goes there too, right after it. The game continues until
# only one pile has cards left. Display every round and the winner.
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


# Some deals make War repeat the same positions forever: the cap guarantees
# that the loop stops.
MAX_ROUNDS = 100


def play_war(pile_one: Drawpile, pile_two: Drawpile) -> None:
    """Play War between two piles and display each round and the result."""
    round_number = 0

    # Every round moves one card from the losing pile to the winning one.
    while len(pile_one) > 0 and len(pile_two) > 0 and round_number < MAX_ROUNDS:
        round_number += 1
        card_one = pile_one.draw()
        card_two = pile_two.draw()

        # > compares ranks through Card.__gt__.
        if card_one > card_two:
            pile_one.add(card_one)
            pile_one.add(card_two)
            winner = "ONE"
        elif card_two > card_one:
            pile_two.add(card_two)
            pile_two.add(card_one)
            winner = "TWO"
        else:
            # Equal ranks (not possible with these piles): each card goes back.
            pile_one.add(card_one)
            pile_two.add(card_two)
            winner = "nobody (tie)"

        print(f"Round {round_number:2}: {card_one} vs {card_two} -> {winner}")

    if len(pile_two) == 0:
        print(f"Player ONE wins after {round_number} rounds with: {pile_one}")
    elif len(pile_one) == 0:
        print(f"Player TWO wins after {round_number} rounds with: {pile_two}")
    else:
        print(f"No winner after {MAX_ROUNDS} rounds.")


pile_one = Drawpile([Card("Diamonds", 2), Card("Hearts", "King"), Card("Clubs", 7)])
pile_two = Drawpile([Card("Hearts", 4), Card("Hearts", 3), Card("Spades", 8)])

play_war(pile_one, pile_two)
