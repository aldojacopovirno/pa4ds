# Assignment
# Calculate the average of an arbitrary number of test scores, which are integers
# between 0 and 100. Repeatedly ask the user for a score or for a stop character.
# If a score is not valid, display an error message and ignore it. Then assign a
# letter grade to the average: A from 90, B from 80, C from 70, D from 60, and F
# below 60. Display the average score and the letter grade.
#
# Solution

STOP_CHARACTER = 'q'

# The lowest average for each letter grade, from the best grade to the worst.
SCALE = {'A': 90, 'B': 80, 'C': 70, 'D': 60, 'F': 0}


def read_scores() -> list[int]:
    """Ask for scores until the stop character, and return the valid ones."""
    scores: list[int] = []

    while True:
        text = input(f"Score (0-100), or '{STOP_CHARACTER}' to stop: ").strip().lower()

        # Check the stop character first: int would reject it as an error.
        if text == STOP_CHARACTER:
            return scores

        try:
            score = int(text)
        except ValueError:
            print("Error: the score must be an integer.")
            continue

        if 0 <= score <= 100:
            scores.append(score)
        else:
            print("Error: the score must be between 0 and 100.")


def letter_grade(average: float) -> str:
    """Return the letter grade of an average score."""
    # The minimums decrease, so the first one reached gives the best grade. There
    # are no gaps between the grades: 89.5 is below 90, so it is a B.
    for letter, minimum in SCALE.items():
        if average >= minimum:
            return letter

    # Only a negative average gets here.
    raise ValueError(f"Invalid average: {average}")


def main() -> None:
    """Read the scores and display their average and letter grade."""
    scores = read_scores()

    # The average of zero scores is undefined.
    if len(scores) == 0:
        print("There are no valid scores.")
        return

    average = sum(scores) / len(scores)
    print(f"Average score: {average:.2f}, letter grade: {letter_grade(average)}")


if __name__ == "__main__":
    main()
