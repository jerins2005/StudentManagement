from student import Student
from manager import StudentManager


def main():
    manager = StudentManager()
    manager.add_student(Student(101, "Aarav Nair", "A"))
    manager.add_student(Student(102, "Diya Menon", "B+"))

    print("Enrolled Students:")
    manager.list_students()


if __name__ == "__main__":
    main()