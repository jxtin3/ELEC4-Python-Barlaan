# p7_classes.py - Student Management System with Classes
# Name: Justine Barlaan
# Section: IV-BSIT B
# Activity Code: P7
# Date: December 5, 2026


# Subject class: one subject that a section takes
class Subject:
    def __init__(self, code, title):
        self.code = code
        self.title = title

    def display(self):
        print(f"  {self.code} - {self.title}")


# Student class: one student and their information
class Student:
    def __init__(self, student_id, name, course, grade):
        self.student_id = student_id
        self.name = name
        self.course = course
        self.__grade = 0          # private attribute (2 underscores)
        self.set_grade(grade)     # check grade before saving it

    # Read the private grade
    def get_grade(self):
        return self.__grade

    # Change the private grade, only if it is from 0 to 100
    def set_grade(self, new_grade):
        if 0 <= new_grade <= 100:
            self.__grade = new_grade
            return True
        else:
            print(f"Invalid grade: {new_grade}. Grade must be from 0 to 100.")
            return False

    # Change the student's name and course
    def update_info(self, new_name, new_course):
        self.name = new_name
        self.course = new_course

    def display_info(self):
        print(f"  ID: {self.student_id} | Name: {self.name} | "
              f"Course: {self.course} | Grade: {self.__grade}")


# Section class: holds many Subject and Student objects
class Section:
    def __init__(self, section_name):
        self.section_name = section_name
        self.subjects = []    # list of Subject objects
        self.students = []    # list of Student objects

    def add_subject(self, subject):
        self.subjects.append(subject)

    def add_student(self, student):
        self.students.append(student)

    def list_subjects(self):
        print(f"\nSubjects of {self.section_name}:")
        for subject in self.subjects:
            subject.display()

    def list_students(self):
        print(f"\nStudents of {self.section_name}:")
        for student in self.students:
            student.display_info()
        print(f"Total students: {len(self.students)}")


# ---------- Main program ----------

print("===== STUDENT MANAGEMENT SYSTEM =====")
print("Programmed by: Justine Barlaan (IV-BSIT B)")

# Create the section
section = Section("IV-BSIT B")

# Create subject objects and add them to the section
python_subject = Subject("ELEC 4", "Python Programming")
node_subject = Subject("ELEC 3", "Node.js")
section.add_subject(python_subject)
section.add_subject(node_subject)

# Create three student objects
student1 = Student("2023-001", "Justine Barlaan", "BSIT", 92)
student2 = Student("2023-002", "Maria Santos", "BSIT", 85)
student3 = Student("2023-003", "Juan Cruz", "BSCS", 78)

# Add the students to the section
section.add_student(student1)
section.add_student(student2)
section.add_student(student3)

# Display everything
section.list_subjects()
section.list_students()

# Update one student
print("\n===== UPDATING JUAN CRUZ =====")
student3.update_info("Juan Dela Cruz", "BSIT")
if student3.set_grade(88):
    print(f"New grade saved: {student3.get_grade()}")

# Try invalid grades
print("\n===== TESTING INVALID GRADES =====")
student3.set_grade(150)
student3.set_grade(-5)
print(f"Grade is still: {student3.get_grade()}")

# Display all students again
print("\n===== AFTER UPDATE =====")
section.list_students()
