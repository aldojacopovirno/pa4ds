# Assignment
# Consider a list of dictionaries, one for each student. Each dictionary maps the
# courses passed by the student to the grades taken, which are at least 18, e.g.
# [{'pds': 20, 'dm': 30}, {'log': 28, 'pds': 30}]. Write a function gby() that
# takes the list and returns a dictionary from each course to the average grade of
# the students who passed it.
#
# Solution

def gby(data: list[dict[str, int]]) -> dict[str, float]:
    """Return the average grade of each course."""
    grades: dict[str, list[int]] = {}

    # Group the grades by course first: an average needs all of them.
    for student in data:
        for course, grade in student.items():
            grades.setdefault(course, []).append(grade)

    averages: dict[str, float] = {}

    # Every course has at least one grade, so the average is always defined.
    for course, values in grades.items():
        averages[course] = sum(values) / len(values)

    return averages


def main() -> None:
    """Display the average grade of each course for some sample students."""
    transcripts = [
        {'pds': 20, 'dm': 30},
        {'log': 28, 'pds': 30},
        {'pds': 25, 'dm': 27},
    ]

    for course, average in gby(transcripts).items():
        print(f"{course}: {average:.2f}")


if __name__ == "__main__":
    main()
