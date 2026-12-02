# Lesson 7: Lists and dictionaries
# Run this in Google Colab (paste each section into its own cell)
# or on your computer with:  python lesson_07_lists_and_dictionaries.py

# --- 1. Lists: many values in one variable ---
scores = [72, 85, 90, 64, 88]
cities = ["Delhi", "Mumbai", "Pune"]
mixed = ["Sara", 25, 1.65, True]   # a list can hold different types

print(scores)
print(cities)
print(len(scores))   # how many items: 5

# --- 2. Indexing: get one item by position (starts at 0!) ---
print(cities[0])     # Delhi   (first)
print(cities[1])     # Mumbai  (second)
print(cities[-1])    # Pune    (last)

# --- 3. Slicing: get part of a list ---
print(scores[0:3])   # [72, 85, 90]  items 0, 1, 2 (stops BEFORE 3)
print(scores[:2])    # [72, 85]      first two
print(scores[-2:])   # [64, 88]      last two

# --- 4. Changing a list ---
cities.append("Jaipur")        # add to the end
print(cities)
cities[1] = "Bengaluru"        # replace an item
print(cities)
cities.remove("Pune")          # remove by value
print(cities)
print("Delhi" in cities)       # True: is it in the list?
print("Pune" in cities)        # False

# --- 5. Useful list functions ---
print(sum(scores))                          # 399
print(min(scores), max(scores))             # 64 90
print(sorted(scores))                       # smallest to largest
print(sorted(scores, reverse=True))         # largest to smallest
average = sum(scores) / len(scores)
print(f"Average score: {average:.1f}")      # 79.8

# --- 6. Dictionaries: values with labels (key -> value) ---
student = {
    "name": "Sara",
    "city": "Delhi",
    "age": 25,
    "lessons_done": 6,
}
print(student)
print(student["name"])          # Sara
print(student["lessons_done"])  # 6

# --- 7. Changing a dictionary ---
student["lessons_done"] = 7     # update a value
student["goal"] = "AI engineer" # add a new key
print(student)
print("age" in student)         # True: is this key there?
print(student.get("email", "not given"))  # safe lookup with a default
print(list(student.keys()))
print(list(student.values()))

# --- 8. Lists inside dictionaries (how real data looks) ---
house = {
    "city": "Pune",
    "bedrooms": 3,
    "size_sqft": 1200,
    "features": ["parking", "lift", "balcony"],
    "price_lakh": 95,
}
print(house["features"])        # the list
print(house["features"][0])     # parking
print(len(house["features"]))   # 3

# --- 9. A list of dictionaries: a tiny dataset ---
# Same data as the Lesson 2 "will the student pass?" table
students = [
    {"hours_studied": 1, "hours_slept": 4, "passed": False},
    {"hours_studied": 2, "hours_slept": 8, "passed": False},
    {"hours_studied": 5, "hours_slept": 7, "passed": True},
    {"hours_studied": 6, "hours_slept": 5, "passed": True},
    {"hours_studied": 8, "hours_slept": 8, "passed": True},
    {"hours_studied": 3, "hours_slept": 6, "passed": False},
]
print(f"Number of examples: {len(students)}")
print(f"First example: {students[0]}")
print(f"Features of example 3: studied {students[2]['hours_studied']}h, slept {students[2]['hours_slept']}h")
print(f"Label of example 3: passed = {students[2]['passed']}")
