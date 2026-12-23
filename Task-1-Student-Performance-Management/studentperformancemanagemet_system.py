
import json
import os

FILE_NAME = "students.json"


def load_students():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    return []


def save_students():
    with open(FILE_NAME, "w") as file:
        json.dump(students, file, indent=4)


students = load_students()


def calculate_grade(percentage):
    if percentage >= 90:
        return "A+"
    elif percentage >= 80:
        return "A"
    elif percentage >= 70:
        return "B"
    elif percentage >= 60:
        return "C"
    elif percentage >= 50:
        return "D"
    else:
        return "Fail"


def add_student():
    print("\n--- Add Student ---")

    name = input("Enter student name: ").strip()
    roll_no = input("Enter roll number: ").strip()

    if not name or not roll_no:
        print("Name and roll number cannot be empty.")
        return

    if any(s["Roll Number"] == roll_no for s in students):
        print("Roll number already exists!")
        return

    marks = []

    for i in range(1, 6):
        while True:
            try:
                mark = float(input(f"Enter subject {i} marks (0-100): "))

                if 0 <= mark <= 100:
                    marks.append(mark)
                    break
                else:
                    print("Enter marks between 0 and 100.")

            except ValueError:
                print("Please enter a valid number.")

    total = sum(marks)
    percentage = total / len(marks)
    grade = calculate_grade(percentage)

    student = {
        "Name": name,
        "Roll Number": roll_no,
        "Marks": marks,
        "Total": total,
        "Percentage": round(percentage, 2),
        "Grade": grade
    }

    students.append(student)
    save_students()

    print("\nStudent added successfully!")


def display_students():
    print("\n--- Student Records ---")

    if not students:
        print("No student records found.")
        return

    for student in students:
        print("\n---------------------------")
        print("Name:", student["Name"])
        print("Roll Number:", student["Roll Number"])
        print("Marks:", student["Marks"])
        print("Total:", student["Total"])
        print("Percentage:", student["Percentage"], "%")
        print("Grade:", student["Grade"])


def search_student():
    roll_no = input("Enter roll number to search: ").strip()

    for student in students:
        if student["Roll Number"] == roll_no:
            print("\nStudent Found!")
            print("Name:", student["Name"])
            print("Roll Number:", student["Roll Number"])
            print("Marks:", student["Marks"])
            print("Total:", student["Total"])
            print("Percentage:", student["Percentage"], "%")
            print("Grade:", student["Grade"])
            return

    print("Student not found.")


def delete_student():
    roll_no = input("Enter roll number to delete: ").strip()

    for student in students:
        if student["Roll Number"] == roll_no:
            students.remove(student)
            save_students()
            print("Student deleted successfully!")
            return

    print("Student not found.")


def main():
    while True:
        print("\n================================")
        print(" STUDENT PERFORMANCE MANAGEMENT")
        print("================================")
        print("1. Add Student")
        print("2. Display Students")
        print("3. Search Student")
        print("4. Delete Student")
        print("5. Exit")

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            add_student()

        elif choice == "2":
            display_students()

        elif choice == "3":
            search_student()

        elif choice == "4":
            delete_student()

        elif choice == "5":
            print("Thank you for using the system!")
            break

        else:
            print("Invalid choice! Try again.")


if __name__ == "__main__":
    main()
