# Lesson 9: Functions
# Run this in Google Colab (paste each section into its own cell)
# or on your computer with:  python lesson_09_functions.py

# --- 1. Functions you already know ---
scores = [72, 85, 90, 64, 88]
print(len(scores))     # len, sum, max, print, round... are all functions
print(max(scores))
print(round(3.14159, 2))

# --- 2. Define your own function ---
def say_hello():
    print("Hello, AI learner!")

say_hello()    # call it
say_hello()    # call it again: write once, use many times

# --- 3. Parameters: give the function some input ---
def greet(name):
    print(f"Hello, {name}!")

greet("Sara")
greet("Ali")

# --- 4. return: give a result back ---
def add_tax(price):
    return price * 1.18

bill = add_tax(600)
print(bill)                    # 708.0
print(add_tax(100) + 50)       # use the result directly: 168.0

# --- 5. Several parameters and default values ---
def final_price(price, discount_pct=0, tax_pct=18):
    after_discount = price * (1 - discount_pct / 100)
    return round(after_discount * (1 + tax_pct / 100), 2)

print(final_price(800))                        # no discount: 944.0
print(final_price(800, 25))                    # 25% off: 708.0
print(final_price(800, discount_pct=25, tax_pct=5))   # named arguments: 630.0

# --- 6. Returning more than one value ---
def min_max_avg(numbers):
    return min(numbers), max(numbers), sum(numbers) / len(numbers)

low, high, avg = min_max_avg(scores)
print(f"Lowest {low}, highest {high}, average {avg:.1f}")

# --- 7. print vs return ---
def double_print(x):
    print(x * 2)       # shows it, but gives nothing back

def double_return(x):
    return x * 2       # gives the value back to use later

a = double_print(5)    # prints 10
b = double_return(5)   # prints nothing
print(a)               # None  <- nothing came back!
print(b)               # 10

# --- 8. Docstrings: explain what your function does ---
def celsius_to_fahrenheit(c):
    """Convert a temperature from Celsius to Fahrenheit."""
    return c * 9 / 5 + 32

print(celsius_to_fahrenheit(37))     # 98.6
help(celsius_to_fahrenheit)

# --- 9. Scope: variables inside a function stay inside ---
def make_total():
    total = 100        # a "local" variable
    return total

print(make_total())
# print(total)  <- would be a NameError: total only exists inside the function

# --- 10. Mini project: predict() and accuracy() ---
students = [
    {"hours_studied": 1, "hours_slept": 4, "passed": False},
    {"hours_studied": 2, "hours_slept": 8, "passed": False},
    {"hours_studied": 5, "hours_slept": 7, "passed": True},
    {"hours_studied": 6, "hours_slept": 5, "passed": True},
    {"hours_studied": 8, "hours_slept": 8, "passed": True},
    {"hours_studied": 3, "hours_slept": 6, "passed": False},
]

def predict(row, feature, threshold):
    """Predict a pass if row[feature] is at least threshold."""
    return row[feature] >= threshold

def accuracy(data, feature, threshold):
    """Percentage of rows where predict() matches the 'passed' label."""
    correct = 0
    for row in data:
        if predict(row, feature, threshold) == row["passed"]:
            correct += 1
    return correct / len(data) * 100

print(f"Rule: hours_studied >= 4 -> {accuracy(students, 'hours_studied', 4):.0f}% accurate")
print(f"Rule: hours_slept   >= 7 -> {accuracy(students, 'hours_slept', 7):.0f}% accurate")

# Try many thresholds and keep the best one: a tiny version of "training"
best_threshold, best_acc = None, 0
for t in range(0, 11):
    acc = accuracy(students, "hours_studied", t)
    print(f"  threshold {t:2d}: {acc:5.1f}%")
    if acc > best_acc:
        best_threshold, best_acc = t, acc
print(f"Best rule found: hours_studied >= {best_threshold} ({best_acc:.0f}% accurate)")
