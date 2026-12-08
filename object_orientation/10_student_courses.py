# Assignment
# A student has a last name, a first name, a date of birth (a date object from
# the datetime module), and an administration number. A course has a name and a
# number. Students can enroll in courses, but not twice in the same one. Create
# a Student class and a Course class. Create several students and several
# courses, and enroll each student in some of the courses. Display a list of
# students showing their number, first name, last name, and age, and for each
# student the courses they are enrolled in.
#
# Solution

from datetime import date


class Course:
    def __init__(self, name: str, number: int):
        self.name = name
        self.number = number

    def __repr__(self) -> str:
        return f"{self.name} ({self.number})"


class Student:
    def __init__(self, first_name: str, last_name: str, birth_date: date,
                 admin_number: int):
        self.first_name = first_name
        self.last_name = last_name
        self.birth_date = birth_date
        self.admin_number = admin_number

        # Each student gets a new empty list, shared with nobody else.
        self.courses = []

    def enroll(self, course: Course) -> None:
        """Add the course, unless the student is already enrolled in it."""
        if course not in self.courses:
            self.courses.append(course)

    def age(self, today: date) -> int:
        """Return the age in whole years on the given day."""
        years = today.year - self.birth_date.year

        # Tuples compare item by item: before the birthday, one year is missing.
        if (today.month, today.day) < (self.birth_date.month, self.birth_date.day):
            years -= 1

        return years


programming = Course("Programming", 101)
statistics = Course("Statistics", 102)
databases = Course("Databases", 103)

students = [
    Student("Ada", "Lovelace", date(2004, 12, 10), 1001),
    Student("Alan", "Turing", date(2003, 6, 23), 1002),
    Student("Grace", "Hopper", date(2005, 12, 9), 1003),
]

students[0].enroll(programming)
students[0].enroll(statistics)
students[1].enroll(programming)
students[1].enroll(databases)
students[1].enroll(programming)  # Ignored: already enrolled.
students[2].enroll(statistics)

today = date.today()
print(f"Students on {today}:")

for student in students:
    print(f"{student.admin_number}  {student.first_name} {student.last_name}, "
          f"age {student.age(today)}")
    for course in student.courses:
        print(f"      - {course}")
