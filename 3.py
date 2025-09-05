# ---------------- Q1 ----------------
def diff_17(n):
    if n > 17:
        return 2 * abs(n - 17)
    else:
        return 17 - n

# ---------------- Q2 ----------------
def test_range(n):
    return (100 <= n <= 1000) or (n == 2000)

# ---------------- Q3 ----------------
def reverse_string(s):
    return s[::-1]

# ---------------- Q4 ----------------
def count_case(s):
    counts = {"UPPER": 0, "LOWER": 0}
    for ch in s:
        if ch.isupper():
            counts["UPPER"] += 1
        elif ch.islower():
            counts["LOWER"] += 1
    return counts

# ---------------- Q5 ----------------
def distinct_list(lst):
    return list(set(lst))

# ---------------- Q6 ----------------
def even_numbers(lst):
    return [x for x in lst if x % 2 == 0]

# ---------------- Q7 ----------------
def robot():
    def move():
        print("Robot is moving...")
    move()

# ---------------- Q8 ----------------
def student(name, age, course):
    print("Arguments passed:")
    print(student.__code__.co_varnames)

# ---------------- Q9 ----------------
def move_robot(x, y, direction):
    if direction == "up":
        y += 1
    elif direction == "down":
        y -= 1
    elif direction == "left":
        x -= 1
    elif direction == "right":
        x += 1
    return (x, y)

# ---------------- Q10 ----------------
def classify_temperature(temp):
    if temp < 15:
        return "Cold"
    elif 15 <= temp <= 30:
        return "Moderate"
    else:
        return "Hot"

# ---------------- Q11 ----------------
def is_goal_reached(path):
    x, y = 0, 0
    for move in path:
        if move == "up":
            y += 1
        elif move == "down":
            y -= 1
        elif move == "left":
            x -= 1
        elif move == "right":
            x += 1
    return (x, y) == (2, 0)

# ---------------- Q12 ----------------
class Student:
    def __init__(self, student_id, student_name, student_class):
        self.student_id = student_id
        self.student_name = student_name
        self.student_class = student_class

    def display(self):
        print("ID:", self.student_id)
        print("Name:", self.student_name)
        print("Class:", self.student_class)

# ---------------- Q13 ----------------
class Student2:
    def __init__(self, sid, name, course):
        self.sid = sid
        self.name = name
        self.course = course

student1 = Student2(101, "Alice", "AI")
student2 = Student2(102, "Bob", "Robotics")

print("Student1:", vars(student1))
print("Student2:", vars(student2))

# ---------------- Q14 ----------------
import math
class Circle:
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return math.pi * self.radius**2

    def perimeter(self):
        return 2 * math.pi * self.radius

# ---------------- Q15 ----------------
class StringHandler:
    def __init__(self):
        self.s = ""

    def get_String(self):
        self.s = input("Enter a string: ")

    def print_String(self):
        print(self.s.upper())

# ---------------- Q16 ----------------
class Robot:
    def __init__(self, name, task, battery_level=100):
        self.name = name
        self.task = task
        self.battery_level = battery_level

    def perform_task(self):
        if self.battery_level >= 10:
            print(f"{self.name} is performing {self.task}")
            self.battery_level -= 10
        else:
            print(f"{self.name} has low battery. Please recharge.")

    def recharge(self):
        self.battery_level = 100
        print(f"{self.name} is fully recharged.")

    def status(self):
        print(f"Name: {self.name}, Task: {self.task}, Battery: {self.battery_level}%")
