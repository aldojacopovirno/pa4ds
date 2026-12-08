# Assignment
# A Sentence is a list of words. A basic Sentence class stores the words and
# displays them separated by spaces. Implement the __len__(), __getitem__(),
# __setitem__(), and __contains__() methods, so that a sentence can be used
# with len(), indexing, index assignment, and the in operator. Test them.
#
# Solution

class Sentence:
    def __init__(self, words: list[str]):
        # Copy the list, so that changing the sentence leaves the caller's list alone.
        self.words = list(words)

    def __repr__(self) -> str:
        return " ".join(self.words)

    def __len__(self) -> int:
        """Return the number of words."""
        return len(self.words)

    def __getitem__(self, index: int) -> str:
        """Return the word at index; a wrong index raises IndexError, as in a list."""
        return self.words[index]

    def __setitem__(self, index: int, word: str) -> None:
        """Replace the word at index."""
        self.words[index] = word

    def __contains__(self, word: str) -> bool:
        """Return True if the word appears in the sentence."""
        return word in self.words


sentence = Sentence(["There", "is", "only", "one", "thing", "to", "do", "better"])
print(f"Sentence: {sentence}")
print(f"Number of words: {len(sentence)}")
print(f"Word at index 5: {sentence[5]}")

sentence[5] = "being"
print(f"After replacing index 5: {sentence}")

print(f"'being' in sentence: {'being' in sentence}")
print(f"'to' in sentence: {'to' in sentence}")
