# p5_file_system.py - Student Information File System
# Name: Justine Barlaan
# Section: IV-BSIT B
# Activity Code: P5
# Date: November 22, 2026

import os
# Python's built-in os module, check if file exist

STUDENTS_FILE = "students.txt"


def load_students():
    # Load student records from the text file.

    # If the file not exist, return empty list.
    students = [] #create empty list
    if os.path.exists(STUDENTS_FILE):
        with open(STUDENTS_FILE, "r") as file: #Opens the file for reading "r"
            for line in file:
                line = line.strip()
                if line:
                    parts = line.split(",")#Cut line at every comma and put pieces into a list
                    if len(parts) == 4:
                        student = {
                            "id": parts[0].strip(),
                            "name": parts[1].strip(),
                            "course": parts[2].strip(),
                            "average": float(parts[3].strip())
                        }
                        students.append(student)
    return students


def save_students(students):
    # Save all student records to the text file.
    # Each student is written on one line: ID, Name, Course, Average
    
    with open(STUDENTS_FILE, "w") as file: #Opens the file for writing w.
        for student in students:
            line = f"{student['id']}, {student['name']}, {student['course']}, {student['average']}\n"
            file.write(line)


def add_student(students):
    # Add a new student record after validating input.
    print("\n--- Add Student ---")
    student_id = input("Enter Student ID: ").strip()

    # Check if ID already exists
    for s in students:
        if s["id"] == student_id:
            print("Error: Student ID already exists.")
            return

    name = input("Enter Full Name: ").strip()
    course = input("Enter Course/Section: ").strip()

    # Validate average with exception handling
    while True:
        try:
            average = float(input("Enter General Average: ").strip())
            if 0 <= average <= 100:
                break
            else:
                print("Average must be between 0 and 100.")
        except ValueError:
            print("Invalid input. Please enter a number.")

    student = {
        "id": student_id,
        "name": name,
        "course": course,
        "average": average
    }
    students.append(student)
    save_students(students)
    print("Student added successfully!")


def display_all(students):
    # Display all student records in a formatted table.
    print("\n--- All Students ---")
    if not students:
        print("No records found.")
        return

    print(f"{'ID':<15} {'Name':<25} {'Course/Section':<20} {'Average':>8}") 
    # <15 means left-align in a space 15 characters wide. >8 == right-align in 8 characters. 
    print("-" * 70)
    for student in students:
        print(f"{student['id']:<15} {student['name']:<25} {student['course']:<20} {student['average']:>8.2f}")
    print(f"\nTotal students: {len(students)}")


def search_by_id(students):
    # Search for a student by ID and display their information.
    print("\n--- Search Student by ID ---")
    search_id = input("Enter Student ID to search: ").strip()

    for student in students:
        if student["id"] == search_id:
            print("\nStudent Found:")
            print(f"  ID: {student['id']}")
            print(f"  Name: {student['name']}")
            print(f"  Course/Section: {student['course']}")
            print(f"  General Average: {student['average']:.2f}")#format decimal
            return

    print("Student not found.")


def update_student(students):
    # Update an existing student's information.
    print("\n--- Update Student ---")
    search_id = input("Enter Student ID to update: ").strip()

    for i, student in enumerate(students): 
        #enumerate() gives you two things per loop
        
        if student["id"] == search_id:
            print("\nCurrent Information:")
            print(f"  Name: {student['name']}")
            print(f"  Course/Section: {student['course']}")
            print(f"  General Average: {student['average']:.2f}")

            print("\nEnter new values (press Enter to keep current):")
            new_name = input(f"Name [{student['name']}]: ").strip()
            new_course = input(f"Course/Section [{student['course']}]: ").strip()

            # Validate average if provided
            new_average = None
            while True:
                avg_input = input(f"General Average [{student['average']:.2f}]: ").strip()
                if not avg_input:
                    break
                try:
                    new_average = float(avg_input)
                    if 0 <= new_average <= 100:
                        break
                    else:
                        print("Average must be between 0 and 100.")
                except ValueError:
                    print("Invalid input. Please enter a number.")

            if new_name:
                students[i]["name"] = new_name
            if new_course:
                students[i]["course"] = new_course
            if new_average is not None:
                students[i]["average"] = new_average

            save_students(students)
            print("Student updated successfully!")
            return

    print("Student not found.")


def show_menu():
    # Display the main menu options.
    print("\n========== Student Information File System ==========")
    print("1. Add Student")
    print("2. Display All Students")
    print("3. Search Student by ID")
    print("4. Update Student")
    print("5. Exit")
    print("=====================================================")


def main():
    # Main program loop.
    students = load_students()
    print(f"Welcome! Loaded {len(students)} student record(s) from {STUDENTS_FILE}")

    while True:
        show_menu()
        try:
            choice = int(input("Enter your choice (1-5): ").strip())
        except ValueError:
            print("Invalid input. Please enter a number from 1 to 5.")
            continue

        if choice == 1:
            add_student(students)
        elif choice == 2:
            display_all(students)
        elif choice == 3:
            search_by_id(students)
        elif choice == 4:
            update_student(students)
        elif choice == 5:
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 5.")


if __name__ == "__main__":
    main() 