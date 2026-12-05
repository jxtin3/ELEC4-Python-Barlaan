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
# P1 – Student Grade Calculator
python set1/p1/p1_grade_calculator.py

# P2 – Custom Module (student_utils)
python set1/p2/p2_main.py

# P3 – Student Record Manager
python set1/p3/p3_record_manager.py

# P4 – Safe Menu Program (Exceptions)
python set1/p4/p4_exceptions.py

# P5 – Student Information File System (Set 2)
# run it inside its own folder so it can find students.txt
cd set2/p5
python p5_file_system.py
cd ../..

# P6 – Recursion Toolkit (Set 2)
python set2/p6/p6_recursion.py

# P7 – Student Management System with Classes (Set 2)
python set2/p7/p7_classes.py

# P8 – Inheritance and Polymorphism (Set 2)
python set2/p8/p8_inheritance.py
```

## Screenshots

### P1 – Student Grade Calculator
| Description | Screenshot |
|---|---|
| Invalid menu choices and viewing results with no grades | ![P1 Validation](set1/p1/screenshots/p1_validation.png) |
| Passing result (average, highest, lowest, pass/fail) | ![P1 Result](set1/p1/screenshots/p1_result.png) |
| Grade input validation and failing result | ![P1 Fail](set1/p1/screenshots/p1_fail.png) |

### P2 – Custom Module: student_utils
| Description | Screenshot |
|---|---|
| Enter grades, view the report with timestamp, and exit | ![P2 Output](set1/p2/screenshots/p2_output.png) |

### P3 – Student Record Manager
| Description | Screenshot |
|---|---|
| Add students | ![P3 Add](set1/p3/screenshots/output1.png) |
| Display all, and remove a name that is not found | ![P3 Not Found](set1/p3/screenshots/output2.png) |
| Remove a student, then display all | ![P3 Remove](set1/p3/screenshots/output3.png) |
| Search by partial name, then exit | ![P3 Search](set1/p3/screenshots/output4.png) |

### P4 – Safe Menu Program (Exceptions)
| Description | Screenshot |
|---|---|
| Divide: ValueError (non-numeric input) | ![P4 ValueError](set1/p4/screenshots/invalid.png) |
| Divide: ZeroDivisionError | ![P4 ZeroDivisionError](<set1/p4/screenshots/division by zero.png>) |
| Open file: FileNotFoundError | ![P4 FileNotFoundError](<set1/p4/screenshots/missing file.png>) |
| Invalid menu choice | ![P4 Invalid Choice](<set1/p4/screenshots/invalid menu choices.png>) |

### P5 – Student Information File System (Set 2)
| Description | Screenshot |
|---|---|
| Display all records and search by ID | ![P5 Display and Search](<set2/p5/screenshots/p5.1_ records saved and search.png>) |
| Update a record | ![P5 Update](set2/p5/screenshots/p5.2_update.png) |
| Exit, reopen, and the records are still there | ![P5 Reopened](<set2/p5/screenshots/p5.3_closed and reopened.png>) |
| Display all after reopening, then exit | ![P5 After Reopening](<set2/p5/screenshots/p5.4_closed and reopened.png>) |

### P6 – Recursion Toolkit (Set 2)
| Description | Screenshot |
|---|---|
| Factorial and Fibonacci | ![P6 Factorial and Fibonacci](<set2/p6/screenshots/p6_factorial and fibonacci.png>) |
| Sum of numbers and recursive search | ![P6 Sum and Search](<set2/p6/screenshots/p6_sum and recursive.png>) |

### P7 – Student Management System with Classes (Set 2)
| Description | Screenshot |
|---|---|
| Subjects and students, updating a student, and rejecting invalid grades | ![P7 Output](set2/p7/screenshots/p7_output.png) |

### P8 – Inheritance and Polymorphism (Set 2)
| Description | Screenshot |
|---|---|
| The same `introduce()` call gives a different message for each class | ![P8 Output](set2/p8/screenshots/p8_output.png) |