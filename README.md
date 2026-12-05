# ELEC 4 – Python Programming: Self-Paced Learning Assignment

| | |
|---|---|
| **Name** | Justine Barlaan |
| **Section** | IV-BSIT B |
| **Course** | ELEC 4 – Python Programming |
| **Instructor** | Carl Gustaf Patrik B. Ferrer |

## Activities

### Set 1 (Nov 23–29, 2026)

| Activity | Description | Folder |
|---|---|---|
| P1 | Student Grade Calculator: menu-driven program built from user-defined functions | [set1/p1](set1/p1) |
| P2 | Custom module `student_utils` used by a separate main program | [set1/p2](set1/p2) |
| P3 | Student Record Manager using lists and sets | [set1/p3](set1/p3) |
| P4 | Safe Menu Program with try / except / else / finally | [set1/p4](set1/p4) |

### Set 2 (Nov 30–Dec 6, 2026)

| Activity | Description | Folder |
|---|---|---|
| P5 | Student Information File System using `students.txt` | [set2/p5](set2/p5) |
| P6 | Recursion Toolkit: factorial, Fibonacci, sum, and search | [set2/p6](set2/p6) |
| P7 | Student Management System with classes | [set2/p7](set2/p7) |
| P8 | Inheritance and Polymorphism with Person, Student, and Teacher | [set2/p8](set2/p8) |

## How to Run

Run these commands from the root of the repository:

```bash
python set1/p1/p1_grade_calculator.py
python set1/p2/p2_main.py
python set1/p3/p3_record_manager.py
python set1/p4/p4_exceptions.py
python set2/p6/p6_recursion.py
python set2/p7/p7_classes.py
python set2/p8/p8_inheritance.py
```

Run P5 from inside its own folder so that it can find `students.txt`:

```bash
cd set2/p5
python p5_file_system.py
```

## Screenshots

### P1 – Student Grade Calculator

Grades entered and a passing report:

![P1 passing result](set1/p1/screenshots/p1_result.png)

Invalid grade input and a failing report:

![P1 invalid grade and fail result](set1/p1/screenshots/p1_fail.png)

Invalid menu choices and no grades yet:

![P1 menu validation](set1/p1/screenshots/p1_validation.png)

### P2 – Custom Module

![P2 output](set1/p2/screenshots/p2_output.png)

### P3 – Student Record Manager

Adding students:

![P3 add students](set1/p3/screenshots/output1.png)

Displaying all students and removing a name that is not found:

![P3 display and student not found](set1/p3/screenshots/output2.png)

Removing a student:

![P3 remove student](set1/p3/screenshots/output3.png)

Searching and exiting:

![P3 search and exit](set1/p3/screenshots/output4.png)

### P4 – Safe Menu Program

Division by zero:

![P4 division by zero](set1/p4/screenshots/division%20by%20zero.png)

Input that is not a number:

![P4 invalid number](set1/p4/screenshots/invalid.png)

Missing file:

![P4 missing file](set1/p4/screenshots/missing%20file.png)

Invalid menu choice:

![P4 invalid menu choice](set1/p4/screenshots/invalid%20menu%20choices.png)

### P5 – Student Information File System

Displaying all records and searching by ID:

![P5 display and search](set2/p5/screenshots/p5.1_%20records%20saved%20and%20search.png)

Updating a record:

![P5 update](set2/p5/screenshots/p5.2_update.png)

Records are still there after closing and reopening the program:

![P5 closed and reopened](set2/p5/screenshots/p5.3_closed%20and%20reopened.png)

![P5 records after reopening](set2/p5/screenshots/p5.4_closed%20and%20reopened.png)

### P6 – Recursion Toolkit

Factorial and Fibonacci:

![P6 factorial and Fibonacci](set2/p6/screenshots/p6_factorial%20and%20fibonacci.png)

Sum of numbers and recursive search:

![P6 sum and search](set2/p6/screenshots/p6_sum%20and%20recursive.png)

### P7 – Student Management System with Classes

![P7 output](set2/p7/screenshots/p7_output.png)

### P8 – Inheritance and Polymorphism

![P8 output](set2/p8/screenshots/p8_output.png)
