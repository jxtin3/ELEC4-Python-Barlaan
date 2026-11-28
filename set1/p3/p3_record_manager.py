# p3_record_manager.py - Student Record Manager
# Name: Justine Barlaan
# Section: IV-BSIT B
# Activity Code: P3
# Date: November 19, 2026

# Import: datetime for timestamp
from datetime import datetime

# student_names = LIST to keep order and allow indexing
# student_set = SET to check duplicates fast (case-insensitive)

student_names = []
student_set = set()


def display_menu():
    print("\n=== STUDENT RECORD MANAGER ===")
    print("1. Add student")
    print("2. Remove student")
    print("3. Search student")
    print("4. Display all students")
    print("5. Exit")
    print("==============================")


def normalize_name(name):
    """Convert to lowercase for case-insensitive comparison."""
    return name.strip().lower()


def add_student():
    name = input("Enter student name: ").strip()
    if not name:
        print("Error: Name cannot be empty.")
        return

    norm = normalize_name(name)
    if norm in student_set:
        print("Error: Student already exists.")
        return

    student_names.append(name)
    student_set.add(norm)
    print("Student added.")


def remove_student():
    name = input("Enter student name to remove: ").strip()
    if not name:
        print("Error: Name cannot be empty.")
        return

    norm = normalize_name(name)
    if norm not in student_set:
        print("Error: Student not found.")
        return

    # Find and remove the original case name
    for i, n in enumerate(student_names):
        if normalize_name(n) == norm:
            student_names.pop(i)
            break

    student_set.remove(norm)
    print("Student removed.")


def search_student():
    query = input("Enter name to search: ").strip().lower()
    if not query:
        print("Error: Search cannot be empty.")
        return

    found = []
    for n in student_names:
        if query in n.lower():
            found.append(n)

    if not found:
        print("No matching students.")
        return

    print("\n=== SEARCH RESULTS ===")
    for i, n in enumerate(found, 1):
        print(str(i) + ". " + n)
    print("======================")


def display_all():
    if not student_names:
        print("No students yet.")
        return

    sorted_names = sorted(student_names, key=lambda x: x.lower())
    print("\n=== ALL STUDENTS ===")
    for i, n in enumerate(sorted_names, 1):
        print(str(i) + ". " + n)
    print("Total: " + str(len(student_names)))
    print("====================")


def main():
    while True:
        display_menu()
        choice = input("Choose (1-5): ")

        if choice == "1":
            add_student()
        elif choice == "2":
            remove_student()
        elif choice == "3":
            search_student()
        elif choice == "4":
            display_all()
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Try again.")

    # Timestamp
    now = datetime.now()
    print("\nProgram ended on: " + str(now))


# Run program
main()

# List vs Set Explanation

# A LIST is an ordered collection that allows duplicates, while a
# SET is an unordered collection that does NOT allow duplicates.
# I used the LIST student_names to keep the original names, so I can
# display them sorted and numbered, and search them by part of a name.
# I used the SET student_set to keep the lowercase names, so checking for a
# duplicate or a missing student is fast, even if the capital letters are different.
# Both are updated together when a student is added or removed.


# FUNCTION 1 FLOW: display_menu ==============
# display_menu() called
#   │
#   ▼
# print the title, choices 1 to 5, and the closing line
#   │
#   ▼
# go back to main()


# FUNCTION 2 FLOW: normalize_name ============
# normalize_name("  Juan Cruz  ") called
#   │
#   ▼
# strip() → "Juan Cruz"
#   │
#   ▼
# lower() → "juan cruz"
#   │
#   ▼
# return "juan cruz"


# FUNCTION 3 FLOW: add_student ===============
# add_student() called
#   │
#   ▼
# user types "Juan Cruz"
#   │
#   ▼
# if the name is empty?  NO
#   (if YES: print error and return)
#   │
#   ▼
# norm = "juan cruz"
#   │
#   ▼
# if norm in student_set?  NO
#   (if YES: print "Student already exists." and return)
#   │
#   ▼
# student_names = ["Juan Cruz"]
# student_set   = {"juan cruz"}
#   │
#   ▼
# print "Student added."


# FUNCTION 4 FLOW: remove_student ============
# student_names = ["Juan Cruz", "Ana Reyes"]
# remove_student() called
#   │
#   ▼
# user types "ANA REYES" → norm = "ana reyes"
#   (if empty: print error and return)
#   │
#   ▼
# if norm not in student_set?  NO, it is in the set
#   (if YES: print "Student not found." and return)
#   │
#   ▼
# i = 0: "juan cruz" == "ana reyes"? NO
# i = 1: "ana reyes" == "ana reyes"? YES → pop(1) → break
#   │
#   ▼
# student_set.remove("ana reyes")
#   │
#   ▼
# print "Student removed."  → student_names = ["Juan Cruz"]


# FUNCTION 5 FLOW: search_student ============
# student_names = ["Juan Cruz", "Maria Dela Cruz", "Ana Reyes"]
# search_student() called
#   │
#   ▼
# user types "CRUZ" → query = "cruz"
#   (if empty: print error and return)
#   │
#   ▼
# found = []
#   │
#   ▼
# "cruz" in "juan cruz"?       YES → add "Juan Cruz"
# "cruz" in "maria dela cruz"? YES → add "Maria Dela Cruz"
# "cruz" in "ana reyes"?       NO
#   │
#   ▼
# if found is empty?  NO
#   (if YES: print "No matching students." and return)
#   │
#   ▼
# print 1. Juan Cruz
#       2. Maria Dela Cruz


# FUNCTION 6 FLOW: display_all ===============
# student_names = ["Juan Cruz", "Maria Dela Cruz", "Ana Reyes"]
# display_all() called
#   │
#   ▼
# if the list is empty?  NO
#   (if YES: print "No students yet." and return)
#   │
#   ▼
# sorted_names = ["Ana Reyes", "Juan Cruz", "Maria Dela Cruz"]
#   │
#   ▼
# print the names numbered 1 to 3
#   │
#   ▼
# print "Total: 3"


# FUNCTION 7 FLOW: main ======================
# main() called
#   │
#   ▼
# while True:
#   │
#   ▼
# display_menu() → user types a choice
#   │
#   ▼
# "1" → add_student()     → back to the top
# "2" → remove_student()  → back to the top
# "3" → search_student()  → back to the top
# "4" → display_all()     → back to the top
# other → "Invalid choice" → back to the top
# "5" → print "Goodbye!" → break
#   │
#   ▼
# print the date and time the program ended