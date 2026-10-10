from collections import Counter
from functools import reduce
import random
from datetime import datetime

students = {
    "Tarun": [82, 91, 78],
    "Karthik": [65, 72, 68],
    "Chadrika": [91, 95, 89],
    "Trisha": [76, 81, 79],
    "Atul": [88, 84, 92]
}

averages = {}

for name, marks in students.items():
    total = reduce(lambda x, y: x + y, marks)
    average = total / len(marks)
    averages[name] = average

print("===== STUDENT PERFORMANCE ANALYZER =====")

for name, avg in averages.items():
    print(name, "Average:", round(avg, 2))

highest_student = max(averages, key=averages.get)

print("\nHighest Average:")
print(highest_student, averages[highest_student])

selected = random.choice(list(students.keys()))
print("\nRandomly Selected Student:")
print(selected)

print("\nCurrent Date:")
print(datetime.now().strftime("%d-%m-%Y"))

# Grade classification
grades = []

for avg in averages.values():
    if avg >= 90:
        grades.append("A")
    elif avg >= 80:
        grades.append("B")
    elif avg >= 70:
        grades.append("C")
    else:
        grades.append("D")

grade_count = Counter(grades)

print("\nGrade Classification:")
print(grade_count)

###################################
# scenario 2 (in whatsApp -> file name =(25-09-2026) Assignment on modules.pdf)
import sys
import random
import math
from collections import defaultdict
from itertools import combinations
from functools import reduce
from datetime import datetime

students = [
    ("Anita", "CSE", 85),
    ("Rahul", "CSE", 78),
    ("Priya", "CSE", 92),
    ("Kiran", "CSE", 80),

    ("Arjun", "AI", 88),
    ("Meena", "AI", 76),
    ("Ravi", "AI", 90),

    ("Sneha", "Data Science", 84),
    ("Vijay", "Data Science", 79),
    ("Pooja", "Data Science", 91),

    ("Aman", "Cyber Security", 86),
    ("Neha", "Cyber Security", 82)
]

# Get team size from command line
if len(sys.argv) != 2:
    print("Usage: python allocation.py <team_size>")
    sys.exit()

team_size = int(sys.argv[1])

# Group students by department
departments = defaultdict(list)

for student in students:
    name, department, marks = student
    departments[department].append((name, marks))

print("===== PROJECT TEAM ALLOCATION =====")
print("Team Size:", team_size)

allocation_date = datetime.now().strftime("%d-%m-%Y")
print("Allocation Date:", allocation_date)

# Select a department
department = random.choice(list(departments.keys()))

students_in_department = departments[department]

# Check enough students
if len(students_in_department) < team_size:
    print("Not enough students in", department)
    sys.exit()

# Generate combinations
possible_teams = list(
    combinations(students_in_department, team_size)
)

# Randomly select one team
selected_team = random.choice(possible_teams)

print("Department:", department)

print("\nSelected Team:")

marks = []

for i, (name, mark) in enumerate(selected_team, 1):
    print(f"{i}. {name} - {mark}")
    marks.append(mark)

# Calculate total using reduce()
total = reduce(lambda x, y: x + y, marks)

# Calculate average
average = total / len(marks)

print("\nTotal Marks:", total)
print("Average Marks:", f"{average:.2f}")