# Lesson 10: Using libraries and reading files
# Run this in Google Colab (paste each section into its own cell)
# or on your computer with:  python lesson_10_libraries_and_files.py

# --- 1. import: borrow code from a library ---
import math

print(math.sqrt(144))     # 12.0
print(math.pi)            # 3.141592653589793
print(math.ceil(4.2))     # 5  (round up)
print(math.floor(4.8))    # 4  (round down)

# --- 2. Three ways to import ---
import statistics                 # 1. whole library
from math import sqrt             # 2. just one function
import statistics as st           # 3. with a short nickname

scores = [72, 85, 90, 64, 88]
print(statistics.mean(scores))    # 79.8
print(sqrt(81))                   # 9.0  (no "math." needed)
print(st.median(scores))          # 85

# --- 3. random: useful for AI (shuffling data, random starting points) ---
import random

random.seed(42)                     # same "random" results every run
print(random.randint(1, 6))         # roll a dice
print(random.choice(["Delhi", "Mumbai", "Pune"]))
cards = [1, 2, 3, 4, 5]
random.shuffle(cards)
print(cards)

# --- 4. datetime: dates and times ---
from datetime import date

start = date(2026, 10, 28)          # the day this course started
lesson_10 = date(2026, 12, 17)
print((lesson_10 - start).days, "days between them")

# --- 5. Writing a text file ---
with open("my_notes.txt", "w") as f:        # "w" = write (creates or replaces)
    f.write("Lesson 9: functions\n")
    f.write("Lesson 10: libraries and files\n")
print("File written!")

# --- 6. Reading a text file ---
with open("my_notes.txt", "r") as f:        # "r" = read
    content = f.read()
print(content)

with open("my_notes.txt") as f:             # read line by line
    for line in f:
        print("->", line.strip())           # strip() removes the newline

# --- 7. Download a CSV file from the internet ---
import urllib.request

url = "https://raw.githubusercontent.com/Nasruddinkhan/ai-road-map/main/datasets/students.csv"
urllib.request.urlretrieve(url, "students.csv")
print("Downloaded students.csv")

with open("students.csv") as f:
    for i, line in enumerate(f):
        print(line.strip())
        if i == 3:                          # just the first 4 lines
            break

# --- 8. Read a CSV into a list of dictionaries ---
import csv

with open("students.csv") as f:
    students = list(csv.DictReader(f))

print(f"Rows: {len(students)}")
print(f"Columns: {list(students[0].keys())}")
print(students[0])

# --- 9. Everything in a CSV is text: convert it! ---
first = students[0]
print(type(first["hours_studied"]))         # <class 'str'>
print(first["hours_studied"] + "1")         # "0" + "1" = "01" (text joining!)
print(int(first["hours_studied"]) + 1)      # 1 (real maths)

for row in students:
    row["hours_studied"] = int(row["hours_studied"])
    row["final_score"] = int(row["final_score"])
    row["passed"] = row["passed"] == "True"

# --- 10. Mini project: analyse the file ---
def accuracy(data, feature, threshold):
    correct = 0
    for row in data:
        if (row[feature] >= threshold) == row["passed"]:
            correct += 1
    return correct / len(data) * 100

all_scores = []
passed = 0
for row in students:
    all_scores.append(row["final_score"])
    if row["passed"]:
        passed += 1

print(f"Students: {len(students)}")
print(f"Average final score: {statistics.mean(all_scores):.1f}")
print(f"Highest: {max(all_scores)}, lowest: {min(all_scores)}")
print(f"Passed: {passed} of {len(students)}")

best_t, best_acc = None, 0
for t in range(0, 11):
    acc = accuracy(students, "hours_studied", t)
    if acc > best_acc:
        best_t, best_acc = t, acc
print(f"Best rule on 40 students: hours_studied >= {best_t} ({best_acc:.1f}% accurate)")
