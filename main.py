class Student:
    def __init__(self, id, name, age):
        self.id = id
        self.name = name
        self.age = age

    def display(self):
        print(f"ID: {self.id}, Name: {self.name}, Age: {self.age}")


class StudentManagementSystem:
    def __init__(self):
        self.students = []

    def add_student(self):
        id = input("Enter ID: ")
        name = input("Enter Name: ")
        age = input("Enter Age: ")
        student = Student(id, name, age)
        self.students.append(student)
        print("✅ Student Added Successfully!")

    def view_students(self):
        if not self.students:
            print("No students found.")
        else:
            for student in self.students:
                student.display()

    def search_student(self):
        id = input("Enter ID to search: ")
        for student in self.students:
            if student.id == id:
                student.display()
                return
        print("❌ Student not found.")

    def delete_student(self):
        id = input("Enter ID to delete: ")
        for student in self.students:
            if student.id == id:
                self.students.remove(student)
                print("🗑️ Student Deleted Successfully!")
                return
        print("❌ Student not found.")


def main():
    system = StudentManagementSystem()

    while True:
        print("\n--- Student Management System ---")
        print("1. Add Student")
        print("2. View Students")
        print("3. Search Student")
        print("4. Delete Student")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == '1':
            system.add_student()
        elif choice == '2':
            system.view_students()
        elif choice == '3':
            system.search_student()
        elif choice == '4':
            system.delete_student()
        elif choice == '5':
            print("Exiting...")
            break
        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()