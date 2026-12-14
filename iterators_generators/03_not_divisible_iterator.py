# Assignment
# Ask the user to enter positive integers. The user can enter as many as
# desired, and enters zero to stop. Then display all the numbers between 1 and
# 100 that are not divisible by any of the integers entered. Display them in a
# for loop, using an iterator to produce the numbers.
#
# Solution

class NotDivisible:
    def __init__(self, start: int, end: int, divisors: list):
        self.current = start
        self.end = end
        self.divisors = divisors

    def __iter__(self) -> "NotDivisible":
        return self

    def __next__(self) -> int:
        # Skip numbers until one is not divisible by any of the divisors.
        while self.current <= self.end:
            number = self.current
            self.current += 1

            if all(number % divisor != 0 for divisor in self.divisors):
                return number

        raise StopIteration


divisors = []

while True:
    try:
        divisor = int(input("Enter a positive integer (0 to stop): "))
    except ValueError:
        print("That is not an integer.")
        continue

    if divisor == 0:
        break

    if divisor < 0:
        print("The integer must be positive.")
    else:
        divisors.append(divisor)

print(f"Numbers between 1 and 100 not divisible by any of {divisors}:")
for number in NotDivisible(1, 100, divisors):
    print(number, end=" ")
print()
