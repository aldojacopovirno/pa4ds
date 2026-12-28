# Assignment
# Consider a list of triplets (e, s, v), where e is the name of a university
# course, s is the id of a student, and v is the grade of the student, who passed
# the exam of the course. Write a function summary() that takes the list and
# returns a dictionary with two keys for each course: the pair ("avg", e), mapped
# to the average grade of the course, and the pair ("top", e), mapped to the list
# of the students who passed the exam with the top grade.
#
# Solution

# No type hint for the values of the result, which are averages or lists of ids.
def summary(records: list[tuple[str, int, int]]) -> dict:
    """Return the average grade and the top students of each course."""
    courses: dict[str, list[tuple[int, int]]] = {}

    # Group the records first, so that each course can be handled on its own.
    for course, student, grade in records:
        courses.setdefault(course, []).append((student, grade))

    result = {}

    # Every course has at least one exam, so max and the average are defined.
    for course, exams in courses.items():
        grades = [grade for _, grade in exams]
        top_grade = max(grades)

        # A tuple is immutable, so it can be used as a key.
        result[('avg', course)] = sum(grades) / len(grades)

        # Several students may share the top grade: keep all of them.
        result[('top', course)] = [student for student, grade in exams if grade == top_grade]

    return result


def main() -> None:
    """Display the summary of some sample exams."""
    records = [
        ('pds', 1, 28), ('pds', 2, 25), ('pds', 3, 28),
        ('dm', 1, 22), ('dm', 3, 30), ('dm', 4, 28),
    ]

    for key, value in summary(records).items():
        print(f"{key}: {value}")


if __name__ == "__main__":
    main()
