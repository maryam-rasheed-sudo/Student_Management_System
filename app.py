import json
import os


# ==============================
# STUDENT CLASS
# ==============================

class Student:

    def __init__(self, student_id, name, age, course, marks=0):
        self.student_id = student_id
        self.name = name
        self.age = age
        self.course = course
        self.marks = marks

    def calculate_grade(self):
        if self.marks >= 80:
            return "A"
        elif self.marks >= 70:
            return "B"
        elif self.marks >= 60:
            return "C"
        elif self.marks >= 50:
            return "D"
        else:
            return "F"

    def display_info(self):
        print("\n----------------------------")
        print("Student ID:", self.student_id)
        print("Name:", self.name)
        print("Age:", self.age)
        print("Course:", self.course)
        print("Marks:", self.marks)
        print("Grade:", self.calculate_grade())
        print("----------------------------")

    def to_dict(self):
        return {
            "student_id": self.student_id,
            "name": self.name,
            "age": self.age,
            "course": self.course,
            "marks": self.marks
        }


# ==============================
# STUDENT MANAGEMENT CLASS
# ==============================

class StudentManagement:

    def __init__(self):
        self.students = []
        self.filename = "students.json"
        self.load_data()

    def load_data(self):
        if os.path.exists(self.filename):
            try:
                with open(self.filename, "r") as file:
                    data = json.load(file)

                self.students = [
                    Student(
                        s["student_id"],
                        s["name"],
                        s["age"],
                        s["course"],
                        s.get("marks", 0)
                    )
                    for s in data
                ]
            except (json.JSONDecodeError, KeyError, TypeError):
                print("Warning: Could not load student data.")

    def save_data(self):
        with open(self.filename, "w") as file:
            json.dump(
                [s.to_dict() for s in self.students],
                file,
                indent=4
            )

    # ADD STUDENT

    def add_student(self):
        print("\n===== ADD NEW STUDENT =====")

        student_id = input("Enter Student ID: ")

        if any(s.student_id == student_id for s in self.students):
            print("Student ID already exists!")
            return

        name = input("Enter Student Name: ")

        try:
            age = int(input("Enter Age: "))
            if age <= 0:
                print("Age must be positive!")
                return
        except ValueError:
            print("Invalid age!")
            return

        course = input("Enter Course: ")

        student = Student(student_id, name, age, course)

        self.students.append(student)
        self.save_data()

        print("Student Added Successfully!")

    # VIEW STUDENTS

    def view_students(self):
        print("\n===== ALL STUDENTS =====")

        if not self.students:
            print("No student records found!")
            return

        for student in self.students:
            student.display_info()

    # SEARCH STUDENT

    def search_student(self):
        print("\n===== SEARCH STUDENT =====")

        student_id = input("Enter Student ID: ")

        for student in self.students:
            if student.student_id == student_id:
                student.display_info()
                return

        print("Student Not Found!")

    # UPDATE STUDENT

    def update_student(self):
        print("\n===== UPDATE STUDENT =====")

        student_id = input("Enter Student ID: ")

        for student in self.students:
            if student.student_id == student_id:

                print("Leave blank to keep existing value.")

                name = input("Enter New Name: ")
                age = input("Enter New Age: ")
                course = input("Enter New Course: ")

                if name.strip():
                    student.name = name

                if age.strip():
                    try:
                        new_age = int(age)
                        if new_age <= 0:
                            print("Age must be positive!")
                            return
                        student.age = new_age
                    except ValueError:
                        print("Invalid age!")
                        return

                if course.strip():
                    student.course = course

                self.save_data()
                print("Student Updated Successfully!")
                return

        print("Student Not Found!")

    # DELETE STUDENT

    def delete_student(self):
        print("\n===== DELETE STUDENT =====")

        student_id = input("Enter Student ID: ")

        for student in self.students:
            if student.student_id == student_id:

                self.students.remove(student)
                self.save_data()

                print("Student Deleted Successfully!")
                return

        print("Student Not Found!")

    # ADD MARKS

    def add_marks(self):
        print("\n===== ADD STUDENT MARKS =====")

        student_id = input("Enter Student ID: ")

        for student in self.students:
            if student.student_id == student_id:

                try:
                    marks = float(input("Enter Marks (0-100): "))

                    if marks < 0 or marks > 100:
                        print("Marks must be between 0 and 100!")
                        return

                    student.marks = marks
                    self.save_data()

                    print("Marks Added Successfully!")
                    print("Grade:", student.calculate_grade())
                    return

                except ValueError:
                    print("Invalid marks!")
                    return

        print("Student Not Found!")


# ==============================
# MAIN MENU
# ==============================

def main():

    system = StudentManagement()

    while True:

        print("\n================================")
        print("    STUDENT MANAGEMENT SYSTEM")
        print("================================")

        print("1. Add New Student")
        print("2. View All Students")
        print("3. Search Student")
        print("4. Update Student")
        print("5. Delete Student")
        print("6. Add Student Marks")
        print("7. Exit")

        print("================================")

        choice = input("Enter Your Choice: ")

        if choice == "1":
            system.add_student()

        elif choice == "2":
            system.view_students()

        elif choice == "3":
            system.search_student()

        elif choice == "4":
            system.update_student()

        elif choice == "5":
            system.delete_student()

        elif choice == "6":
            system.add_marks()

        elif choice == "7":
            print("Thank you for using Student Management System!")
            break

        else:
            print("Invalid Choice! Please Try Again.")


# PROGRAM STARTS HERE

if __name__ == "__main__":
    main()