# Lesson 7/48 · Phase 2: Lists and Dictionaries

> **Why this matters:** AI runs on *lots* of data: thousands of rows, each with many features. In Lesson 6 one variable held one value. Lists and dictionaries let one variable hold **many** values, and together they're how data looks inside Python before it ever reaches a model.

🎉 **Welcome to Phase 2: Python for AI!**

### ▶️ Run this lesson's code

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Nasruddinkhan/ai-road-map/blob/main/phase-2-python-for-ai/lesson-07-lists-and-dictionaries/lesson_07_lists_and_dictionaries.ipynb)

| Way | How |
|---|---|
| **Google Colab** (easiest) | Click **Open in Colab** above, then **Runtime → Run all**. Edit any cell and run it again. **File → Save a copy in Drive** keeps your changes. |
| **View on GitHub** | Open [`lesson_07_lists_and_dictionaries.ipynb`](lesson_07_lists_and_dictionaries.ipynb) to see the code and its output. |
| **GitHub Actions** | Repo **Actions** tab → **Run lesson code** → **Run workflow**, type `07`. |
| **Plain Python file** | [`lesson_07_lists_and_dictionaries.py`](lesson_07_lists_and_dictionaries.py) |

## The core idea

| | List | Dictionary |
|---|---|---|
| **What it is** | An **ordered row** of values | **Labelled** values: key → value |
| **Brackets** | Square `[ ]` | Curly `{ }` |
| **Get an item by** | Position (number): `scores[0]` | Key (label): `student["name"]` |
| **Example** | `[72, 85, 90]` | `{"name": "Sara", "age": 25}` |
| **Use it for** | Many values of the same kind | Facts about one thing |

### Everyday analogy 🛒 📇

- A **list** is a **shopping list**: items in order. "The 1st item, the 2nd item…"
- A **dictionary** is a **contact card**: each value has a label. You don't ask for "the 3rd thing on the card", you ask for "the **phone number**".

```
List:        index →   0       1        2
            cities = ["Delhi","Mumbai","Pune"]

Dictionary:  student = { "name" : "Sara",
                         "city" : "Delhi",
                         "age"  : 25 }
                          ↑ key     ↑ value
```

## 1. Lists

```python
scores = [72, 85, 90, 64, 88]
cities = ["Delhi", "Mumbai", "Pune"]

print(len(scores))   # 5
```

### Indexing: positions start at **0**

```python
print(cities[0])     # Delhi   ← first item is 0, not 1!
print(cities[1])     # Mumbai
print(cities[-1])    # Pune    ← -1 means "last"
```

⚠️ `cities[3]` gives `IndexError: list index out of range`. There are 3 items, so the positions are 0, 1 and 2.

### Slicing: get part of a list

```python
print(scores[0:3])   # [72, 85, 90]   from 0 up to (not including) 3
print(scores[:2])    # [72, 85]       first two
print(scores[-2:])   # [64, 88]       last two
```

You'll use slicing constantly in AI, for example to split data into "first 80% for training, last 20% for testing" (Lesson 23).

### Changing a list

```python
cities.append("Jaipur")    # add to the end   → ['Delhi', 'Mumbai', 'Pune', 'Jaipur']
cities[1] = "Bengaluru"    # replace          → ['Delhi', 'Bengaluru', 'Pune', 'Jaipur']
cities.remove("Pune")      # remove by value  → ['Delhi', 'Bengaluru', 'Jaipur']
print("Delhi" in cities)   # True
```

### Useful list functions

| Code | Result | Meaning |
|---|---|---|
| `len(scores)` | `5` | How many items |
| `sum(scores)` | `399` | Add them all |
| `min(scores)` / `max(scores)` | `64` / `90` | Smallest / largest |
| `sorted(scores)` | `[64, 72, 85, 88, 90]` | Sorted copy |
| `sorted(scores, reverse=True)` | `[90, 88, 85, 72, 64]` | Largest first |
| `sum(scores) / len(scores)` | `79.8` | Average (the **mean**, Lesson 17) |

## 2. Dictionaries

```python
student = {
    "name": "Sara",
    "city": "Delhi",
    "age": 25,
    "lessons_done": 6,
}

print(student["name"])          # Sara
print(student["lessons_done"])  # 6
```

Each entry is a **key: value** pair. Keys are usually text; values can be anything.

### Changing a dictionary

```python
student["lessons_done"] = 7       # update an existing key
student["goal"] = "AI engineer"   # add a new key
print("age" in student)           # True: checks the keys
```

### Safe lookups

```python
student["email"]                       # ❌ KeyError: 'email'
student.get("email", "not given")      # ✅ 'not given'
```

`.get()` returns a default instead of crashing when a key is missing. Real data often has missing values (Lesson 13), so this is a handy habit.

```python
print(list(student.keys()))    # ['name', 'city', 'age', 'lessons_done', 'goal']
print(list(student.values()))  # ['Sara', 'Delhi', 25, 7, 'AI engineer']
```

## 3. Putting them together: how real data looks

**A list inside a dictionary:**

```python
house = {
    "city": "Pune",
    "bedrooms": 3,
    "size_sqft": 1200,
    "features": ["parking", "lift", "balcony"],
    "price_lakh": 95,
}
print(house["features"][0])   # parking
```

Read `house["features"][0]` left to right: take `house` → get its `"features"` list → take item `0`.

**A list of dictionaries = a dataset.** Here is the Lesson 2 "will the student pass?" table, in Python:

```python
students = [
    {"hours_studied": 1, "hours_slept": 4, "passed": False},
    {"hours_studied": 2, "hours_slept": 8, "passed": False},
    {"hours_studied": 5, "hours_slept": 7, "passed": True},
    {"hours_studied": 6, "hours_slept": 5, "passed": True},
    {"hours_studied": 8, "hours_slept": 8, "passed": True},
    {"hours_studied": 3, "hours_slept": 6, "passed": False},
]

print(len(students))                    # 6 examples
print(students[2]["hours_studied"])     # 5  ← a feature
print(students[2]["passed"])            # True ← the label
```

| Lesson 2 idea | In Python |
|---|---|
| The dataset (table) | the **list** `students` |
| One example (row) | one **dictionary** in the list |
| Features (columns) | keys like `"hours_studied"` |
| Label (right answer) | the `"passed"` key |

This is exactly the shape of data you'll load from files (Lesson 10) and turn into Pandas tables (Lesson 12).

## Try it yourself (20 min)

Open the notebook in Colab (button above) and add your own cells:

1. **My week:** make a list `steps` with your step count (or study minutes) for 7 days. Print the total, the average, the best day's number and the worst day's number.
2. **Indexing:** print the first day, the last day, and the middle three days (use a slice).
3. **About me:** make a dictionary `me` with keys `name`, `city`, `age` and `favourite_food`. Print one sentence using an f-string and values from the dictionary.
4. **Update it:** add a key `"lessons_done"` with the value `7`, then change `city` to another city. Print the dictionary.
5. **Mini dataset:** make a list of 3 dictionaries, one per phone (or laptop) you'd consider buying, with keys `"name"`, `"price"` and `"rating"`. Print the price of the second phone and how many phones are in the list.
6. **Fix the errors:**

   ```python
   fruits = ["apple", "banana", "mango"]
   print(fruits[3])

   person = {"name": "Ali"}
   print(person["age"])
   ```

### My answers

| Task | My code | Output |
|---|---|---|
| My week: total / average / best / worst | | |
| First, last, middle three | | |
| About me sentence | | |
| Updated dictionary | | |
| Mini dataset | | |
| Fixed errors | | |

## Go deeper (free)

**The official Python tutorial: "Data Structures"** covers more list methods and dictionaries with short examples.
👉 https://docs.python.org/3/tutorial/datastructures.html

## Quick check

1. What's the index of the **first** item in a list? And how do you get the **last** item?
2. `nums = [10, 20, 30, 40, 50]`. What is `nums[1:4]`?
3. What's the difference between how you get a value from a list and from a dictionary?
4. Which method adds an item to the end of a list?
5. What happens with `student["email"]` if there's no `"email"` key, and what's the safe alternative?
6. In a dataset stored as a list of dictionaries, what does one dictionary represent?

## Next time

**Lesson 8: If-statements and loops** (making decisions, and doing something for every item in a list).

---

<details>
<summary><b>Answers</b> (click to reveal)</summary>

1. `0`. The last item is `my_list[-1]`.
2. `[20, 30, 40]` (indexes 1, 2 and 3; it stops before 4).
3. Lists use a **position number** (`scores[0]`); dictionaries use a **key** (`student["name"]`).
4. `.append()`, e.g. `cities.append("Jaipur")`.
5. You get a `KeyError`. Use `student.get("email", "not given")` instead.
6. One example (one row): its keys are the features and the label.

</details>
