# Assignment
# Manage the enrollment of students in university courses. A Student class has an
# identifier, which is unique, and a name, and can display itself. A Course class
# has a code and the list of its enrolled students, with methods to enroll a
# student, remove a student, count the enrolled students, and check if a student
# is enrolled. Then define a subclass LimitedCourse, with a maximum number of
# students: when the course is full, any further enrollment is rejected. Test all
# the methods.
#
# Solution

class Student:
    def __init__(self, identifier: int, name: str):
        self.identifier = identifier
        self.name = name

    def __repr__(self) -> str:
        return f"Student({self.identifier}, {self.name!r})"

    def __str__(self) -> str:
        return f"{self.name} (id: {self.identifier})"

    # The identifier is unique, so it is enough to tell if two objects represent
    # the same student. The in operator and list.remove() rely on this method.
    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Student):
            return NotImplemented
        return self.identifier == other.identifier

    # A class that defines only __eq__ loses its hash: equal students must have
    # the same one to work in sets and as dictionary keys.
    def __hash__(self) -> int:
        return hash(self.identifier)


class Course:
    def __init__(self, code: str):
        self.code = code
        self.enrolled_students: list[Student] = []

    def __repr__(self) -> str:
        return f"Course({self.code!r}, {self.enrolled_students})"

    def enroll(self, student: Student) -> None:
        """Add the student to the course, unless they are already enrolled."""
        if self.is_enrolled(student):
            raise ValueError(f"{student} is already enrolled in {self.code}.")

        self.enrolled_students.append(student)

    def remove(self, student: Student) -> None:
        """Remove the student from the course, if they are enrolled."""
        if not self.is_enrolled(student):
            raise ValueError(f"{student} is not enrolled in {self.code}.")

        self.enrolled_students.remove(student)

    def student_count(self) -> int:
        """Return the number of enrolled students."""
        return len(self.enrolled_students)

    def is_enrolled(self, student: Student) -> bool:
        """Return True if the student is enrolled in the course."""
        return student in self.enrolled_students


class LimitedCourse(Course):
    def __init__(self, code: str, max_students: int):
        super().__init__(code)
        self.max_students = max_students

    def enroll(self, student: Student) -> None:
        """Add the student to the course, unless it is full."""
        if self.student_count() >= self.max_students:
            raise ValueError(f"{self.code} is full ({self.max_students} students).")

        # The base class still checks that the student is not already enrolled.
        super().enroll(student)


def main() -> None:
    """Show enrollments and removals on two sample courses."""
    alice = Student(1, "Alice")
    bob = Student(2, "Bob")
    charlie = Student(3, "Charlie")

    course = Course("CS101")
    course.enroll(alice)
    course.enroll(bob)
    print(f"Course: {course}")
    print(f"Enrolled students: {course.student_count()}")

    # A different object with the same identifier is the same student.
    print(f"Is student 1 enrolled? {course.is_enrolled(Student(1, 'Alice'))}")
    print(f"Is {charlie} enrolled? {course.is_enrolled(charlie)}")

    try:
        course.enroll(alice)
    except ValueError as error:
        print(f"Error: {error}")

    course.remove(alice)
    print(f"Enrolled students after removing {alice}: {course.student_count()}")

    try:
        course.remove(alice)
    except ValueError as error:
        print(f"Error: {error}")

    limited_course = LimitedCourse("CS102", 2)
    print(f"\nCourse: {limited_course}, at most {limited_course.max_students} students")

    for student in [alice, bob, charlie]:
        try:
            limited_course.enroll(student)
            print(f"{student} enrolled in {limited_course.code}.")
        except ValueError as error:
            print(f"{student} rejected: {error}")

    print(f"Enrolled students: {limited_course.student_count()}")


if __name__ == "__main__":
    main()
