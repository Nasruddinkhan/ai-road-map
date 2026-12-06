# Lesson 8: If-statements and loops
# Run this in Google Colab (paste each section into its own cell)
# or on your computer with:  python lesson_08_if_statements_and_loops.py

# --- 1. Comparisons: questions with a True/False answer ---
age = 20
print(age > 18)     # True   greater than
print(age < 18)     # False  less than
print(age >= 20)    # True   greater than or equal
print(age == 20)    # True   equal to (two = signs!)
print(age != 20)    # False  not equal to

# --- 2. if / else: do something only when a condition is True ---
temperature = 34
if temperature > 30:
    print("It's hot. Drink water!")
else:
    print("Nice weather.")

# --- 3. elif: more than two choices ---
score = 72
if score >= 90:
    grade = "A"
elif score >= 75:
    grade = "B"
elif score >= 50:
    grade = "C"
else:
    grade = "Fail"
print(f"Score {score} -> grade {grade}")

# --- 4. and / or / not: combine conditions ---
hours_studied = 5
hours_slept = 7
if hours_studied >= 4 and hours_slept >= 6:
    print("Well prepared!")
is_weekend = False
is_holiday = True
if is_weekend or is_holiday:
    print("No class today.")
if not is_weekend:
    print("It's a weekday.")

# --- 5. for loop: repeat for every item in a list ---
cities = ["Delhi", "Mumbai", "Pune"]
for city in cities:
    print(f"Hello from {city}!")

# --- 6. range(): repeat a set number of times ---
for i in range(3):          # 0, 1, 2
    print("Repeat number", i)
for lesson in range(6, 9):  # 6, 7, 8 (stops BEFORE 9)
    print(f"Lesson {lesson}")

# --- 7. Building up a result in a loop ---
scores = [72, 85, 90, 64, 88]
total = 0
for s in scores:
    total = total + s       # same as: total += s
print(f"Total: {total}")    # 399

high_scores = []
for s in scores:
    if s >= 80:
        high_scores.append(s)
print(f"Scores of 80 or more: {high_scores}")   # [85, 90, 88]

# --- 8. Looping over a dictionary ---
student = {"name": "Sara", "city": "Delhi", "age": 25}
for key, value in student.items():
    print(f"{key}: {value}")

# --- 9. while loop: repeat while a condition is True ---
savings = 0
months = 0
while savings < 10000:
    savings += 1500
    months += 1
print(f"Saved {savings} in {months} months")   # 10500 in 7 months

# --- 10. break and continue ---
for n in [3, 8, -1, 5]:
    if n < 0:
        print("Found a negative number, stopping.")
        break               # leave the loop completely
    print(n)

for n in [1, 2, 3, 4, 5]:
    if n == 3:
        continue            # skip just this one
    print(n)

# --- 11. Mini project: a hand-written "model" + accuracy ---
# The Lesson 2 / Lesson 7 dataset
students = [
    {"hours_studied": 1, "hours_slept": 4, "passed": False},
    {"hours_studied": 2, "hours_slept": 8, "passed": False},
    {"hours_studied": 5, "hours_slept": 7, "passed": True},
    {"hours_studied": 6, "hours_slept": 5, "passed": True},
    {"hours_studied": 8, "hours_slept": 8, "passed": True},
    {"hours_studied": 3, "hours_slept": 6, "passed": False},
]

correct = 0
for row in students:
    # Our rule (the "model"): predict a pass if studied 4+ hours
    if row["hours_studied"] >= 4:
        prediction = True
    else:
        prediction = False

    if prediction == row["passed"]:
        correct += 1
        result = "correct"
    else:
        result = "WRONG"
    print(f"studied {row['hours_studied']}h -> predicted {prediction}, actual {row['passed']} ({result})")

accuracy = correct / len(students) * 100
print(f"Accuracy: {correct}/{len(students)} = {accuracy:.0f}%")
