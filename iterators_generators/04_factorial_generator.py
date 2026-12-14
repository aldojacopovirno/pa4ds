# Assignment
# Create a generator that produces factorials: the first value is 1!, the second
# 2!, the third 3!, and so on, up to 10!. Do not calculate each factorial from
# scratch, but use the value of the previous cycle.
#
# Solution

from typing import Iterator


def factorials(last: int) -> Iterator[int]:
    """Yield the factorials from 1! up to last!."""
    factorial = 1

    for number in range(1, last + 1):
        # yield pauses the function and keeps its variables, so the previous
        # factorial is still available here: n! = (n - 1)! * n.
        factorial *= number
        yield factorial


for number, factorial in enumerate(factorials(10), start=1):
    print(f"{number}! = {factorial}")
