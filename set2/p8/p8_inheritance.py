# p8_inheritance.py - Inheritance and Polymorphism
# Name: Justine Barlaan
# Section: IV-BSIT B
# Activity Code: P8
# Date: December 5, 2026


# Parent class: has the common attributes of every person
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def introduce(self):
        print(f"Hi, I am {self.name}, {self.age} years old.")


# Child class: Student inherits from Person
class Student(Person):
    def __init__(self, name, age, course):
        super().__init__(name, age)    # let Person save the name and age
        self.course = course           # Student's own attribute

    # Override: replaces the introduce() of Person
    def introduce(self):
        print(f"Hi, I am {self.name}, {self.age} years old. "
              f"I am a student taking {self.course}.")


# Child class: Teacher inherits from Person
class Teacher(Person):
    def __init__(self, name, age, subject):
        super().__init__(name, age)    # let Person save the name and age
        self.subject = subject         # Teacher's own attribute

    # Override: replaces the introduce() of Person
    def introduce(self):
        print(f"Good day, I am {self.name}, {self.age} years old. "
              f"I teach {self.subject}.")


# ---------- Main program ----------

print("===== INHERITANCE AND POLYMORPHISM =====")
print("Programmed by: Justine Barlaan (IV-BSIT B)")

# Create objects of the different classes
person = Person("Ana Reyes", 40)
student = Student("Justine Barlaan", 22, "BSIT")
teacher = Teacher("Mr. Carl Ferrer", 35, "Python Programming")

# Put the different objects in one list
people = [person, student, teacher]

# Polymorphism: same method call, different output
for p in people:
    print(f"\n[{type(p).__name__}]")    # shows the class name
    p.introduce()


# EXPLANATION:
# Person is the parent class, and Student and Teacher are child classes
# that inherit its name and age attributes using super().__init__().
# Each child class also adds its own attribute, which is course for
# Student and subject for Teacher. Both children override introduce()
# so that each one gives a different message. This is polymorphism,
# because the loop calls the same introduce() on every object in the
# list, but the output depends on the class of the object.
