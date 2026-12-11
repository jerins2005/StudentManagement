from student import Student


class StudentManager:
    def __init__(self):
        self.students = []

    def add_student(self, student: Student) -> None:
        self.students.append(student)

    def list_students(self) -> None:
        for student in self.students:
            print(student)