# student_utils.py - Custom Module
# Name: Justine Barlaan
# Section: IV-BSIT B
# Activity Code: P2
# Date: November 18, 2026


# Function 1 to compute average
def compute_average(grades):
    if len(grades) == 0:
        return 0
    total = 0
    for g in grades:
        total = total + g
    return total / len(grades)


# Function 2 to get highest grade
def get_highest(grades):
    if len(grades) == 0:
        return 0
    highest = grades[0]
    for g in grades:
        if g > highest:
            highest = g
    return highest


# Function 3 to get lowest grade
def get_lowest(grades):
    if len(grades) == 0:
        return 0
    lowest = grades[0]
    for g in grades:
        if g < lowest:
            lowest = g
    return lowest


# Function 4 to determine if passorfail
def get_pass_fail(grades):
    avg = compute_average(grades)
    if avg >= 75:
        return "PASS"
    else:
        return "FAIL"


# FUNCTION 1 FLOW: compute_average ===========
# compute_average([85.0, 90.0, 75.0]) called
#   │
#   ▼
# if len(grades) == 0?  NO
#   │
#   ▼
# total = 0
#   │
#   ▼
# Loop 1: g = 85.0 → total = 85.0
# Loop 2: g = 90.0 → total = 175.0
# Loop 3: g = 75.0 → total = 250.0
#   │
#   ▼
# return 250.0 / 3 → 83.33...


# FUNCTION 2 FLOW: get_highest ===============
# get_highest([85.0, 90.0, 75.0]) called
#   │
#   ▼
# if len(grades) == 0?  NO
#   │
#   ▼
# highest = grades[0] = 85.0
#   │
#   ▼
# Loop 1: 85.0 > 85.0? NO  → highest stays 85.0
# Loop 2: 90.0 > 85.0? YES → highest = 90.0
# Loop 3: 75.0 > 90.0? NO  → highest stays 90.0
#   │
#   ▼
# return 90.0


# FUNCTION 3 FLOW: get_lowest ================
# get_lowest([85.0, 90.0, 75.0]) called
#   │
#   ▼
# if len(grades) == 0?  NO
#   │
#   ▼
# lowest = grades[0] = 85.0
#   │
#   ▼
# Loop 1: 85.0 < 85.0? NO  → lowest stays 85.0
# Loop 2: 90.0 < 85.0? NO  → lowest stays 85.0
# Loop 3: 75.0 < 85.0? YES → lowest = 75.0
#   │
#   ▼
# return 75.0


# FUNCTION 4 FLOW: get_pass_fail =============
# get_pass_fail([85.0, 90.0, 75.0]) called
#   │
#   ▼
# avg = compute_average(grades) → 83.33...
#   │
#   ▼
# if 83.33 >= 75?  YES
#   │
#   ▼
# return "PASS"
#
# If the grades are [60.0, 70.0]:
# avg = 65.0 → 65.0 >= 75? NO → return "FAIL"