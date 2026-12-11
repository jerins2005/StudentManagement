from student import Student


class StudentManager:
    def __init__(self):
        self.students = []

    def add_student(self, student: Student) -> None:
        self.students.append(student)

    def list_students(self) -> None:
        for student in self.students:
            print(student)

    def find_student(self, student_id: int):
        for student in self.students:
            if student.student_id == student_id:
                return student
        return None
    def remove_student(self, student_id: int) -> bool:
        student = self.find_student(student_id)
        if student:
            self.students.remove(student)
            return True
        return False