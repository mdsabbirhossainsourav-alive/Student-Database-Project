class StudentDatabase:
    student_list = []
    @classmethod
    def add_student(cls, student_obj):
        """Inserts a Student object into student_list."""
        cls.student_list.append(student_obj)
class Student:
    def __init__(self, student_id, name, department, is_enrolled=False):
        self.__student_id = student_id
        self.__name = name
        self.__department = department
        self.__is_enrolled = is_enrolled
        StudentDatabase.add_student(self)
    @property
    def student_id(self):
        return self.__student_id
    def enroll_student(self):
        """Enrolls the student if not already enrolled."""
        if self.__is_enrolled:
            raise ValueError(f"Student {self.__student_id} is already enrolled.")
        self.__is_enrolled = True
    def drop_student(self):
        """Drops the student if currently enrolled."""
        if not self.__is_enrolled:
            raise ValueError(f"Student {self.__student_id} is not enrolled.")
        self.__is_enrolled = False
    def view_student_info(self):
        """Displays the student's details."""
        print(
            f"ID: {self.__student_id}, Name: {self.__name}, "
            f"Department: {self.__department}, Enrolled: {self.__is_enrolled}"
        )
def find_student(student_id):
    """Helper function to find a student by ID in StudentDatabase."""
    for student in StudentDatabase.student_list:
        if student.student_id == student_id:
            return student
    return None
def main():
    Student("S101", "Tamzid Ali", "Computer Science", True)
    Student("S102", "jihad Islam", "Electronics", False)
    Student("S103", "Monir Khan", "Chemistry", True)
    while True:
        print("\n--- Student Management Menu ---")
        print("1. View All Students")
        print("2. Enroll Student")
        print("3. Drop Student")
        print("4. Exit")
        choice = input("Enter your choice (1-4): ").strip()
        if choice == "1":
            if not StudentDatabase.student_list:
                print("No students in the database.")
            else:
                for student in StudentDatabase.student_list:
                    student.view_student_info()
        elif choice == "2":
            student_id = input("Enter Student ID to enroll: ").strip()
            student = find_student(student_id)
            if student is None:
                print(f"Error: Student ID {student_id} not found.")
            else:
                try:
                    student.enroll_student()
                    print(f"Student {student_id} has been enrolled.")
                except ValueError as e:
                    print(f"Error: {e}")
        elif choice == "3":
            student_id = input("Enter Student ID to drop: ").strip()
            student = find_student(student_id)
            if student is None:
                print(f"Error: Student ID {student_id} not found.")
            else:
                try:
                    student.drop_student()
                    print(f"Student {student_id} has been dropped.")
                except ValueError as e:
                    print(f"Error: {e}")
        elif choice == "4":
            print("Exiting the system. Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number between 1 and 4.")
if __name__ == "__main__":
    main()
