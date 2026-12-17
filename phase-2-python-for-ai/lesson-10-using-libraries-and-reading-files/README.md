# Lesson 10/48 · Phase 2: Using Libraries and Reading Files

> **Why this matters:** Nobody builds AI from scratch. You **import libraries**, code other people wrote and tested, so you can do in one line what would take you weeks. And real data lives in **files**, not typed into your code. This lesson connects both: you'll download a real CSV file and analyse 40 students with the functions from Lesson 9.

### ▶️ Run this lesson's code

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Nasruddinkhan/ai-road-map/blob/main/phase-2-python-for-ai/lesson-10-using-libraries-and-reading-files/lesson_10_libraries_and_files.ipynb)

| Way | How |
|---|---|
| **Google Colab** (easiest) | Click **Open in Colab** above, then **Runtime → Run all**. Edit any cell and run it again. **File → Save a copy in Drive** keeps your changes. |
| **View on GitHub** | Open [`lesson_10_libraries_and_files.ipynb`](lesson_10_libraries_and_files.ipynb) to see the code and its output. |
| **GitHub Actions** | Repo **Actions** tab → **Run lesson code** → **Run workflow**, type `10`. |
| **Plain Python file** | [`lesson_10_libraries_and_files.py`](lesson_10_libraries_and_files.py) |

📊 **Dataset:** [`datasets/students.csv`](../../datasets/students.csv), 40 made-up students with study hours, sleep, attendance and exam scores.

## The core idea

| Word | Meaning | Example |
|---|---|---|
| **Library** (or package / module) | A collection of ready-made functions | `math`, `random`, `pandas` |
| **`import`** | Load a library so you can use it | `import math` |
| **Standard library** | Libraries that come **built into** Python | `math`, `random`, `csv`, `datetime` |
| **Third-party library** | Libraries you **install** | `numpy`, `pandas`, `matplotlib` |
| **File** | Data saved on disk | `my_notes.txt`, `students.csv` |
| **CSV** | "Comma-Separated Values": a table saved as plain text | `name,age` / `Sara,25` |

### Everyday analogy: a toolbox 🧰

You don't forge your own hammer before hanging a picture. You open the toolbox and take one out. `import math` is opening the toolbox; `math.sqrt()` is using a tool from it.

## 1. `import`

```python
import math

math.sqrt(144)     # 12.0
math.pi            # 3.141592653589793
math.ceil(4.2)     # 5  (round up)
math.floor(4.8)    # 4  (round down)
```

Use `library.function()`: the dot means "the `sqrt` that lives inside `math`".

### Three ways to import

| Style | Code | Then use |
|---|---|---|
| Whole library | `import statistics` | `statistics.mean(scores)` |
| One function | `from math import sqrt` | `sqrt(81)` |
| With a nickname | `import statistics as st` | `st.median(scores)` |

Nicknames are a strong convention in AI. You'll write these lines hundreds of times:

```python
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
```

## 2. Handy standard libraries

```python
import random
random.seed(42)                  # makes "random" repeatable
random.randint(1, 6)             # a dice roll
random.choice(["Delhi", "Mumbai", "Pune"])
random.shuffle(cards)            # shuffle a list in place
```

**Why `seed` matters in AI:** models use randomness (shuffling data, random starting weights). Setting a seed means you, and anyone re-running your notebook, get **the same results**, so experiments are reproducible.

```python
from datetime import date
start = date(2026, 10, 28)
today = date(2026, 12, 17)
(today - start).days   # 50
```

## 3. Installing libraries

Third-party libraries must be installed first. In **Colab**, NumPy, Pandas, Matplotlib and scikit-learn are **already installed**. For anything else, run this in a cell:

```python
!pip install some-library
```

The `!` tells Colab "run this as a system command, not Python". On your own computer you'd type `pip install some-library` in a terminal.

## 4. Writing and reading text files

```python
with open("my_notes.txt", "w") as f:    # "w" = write
    f.write("Lesson 9: functions\n")
    f.write("Lesson 10: libraries and files\n")

with open("my_notes.txt", "r") as f:    # "r" = read
    content = f.read()
print(content)
```

| Mode | Meaning |
|---|---|
| `"r"` | Read (the default) |
| `"w"` | Write: **creates or replaces** the file ⚠️ |
| `"a"` | Append: adds to the end |

- `\n` means "new line".
- `with ... as f:` opens the file and **closes it automatically** when the indented block ends. Always use it.
- Read line by line with `for line in f:` and use `line.strip()` to remove the newline.

📁 In Colab, click the **folder icon** on the left to see files you created. They're deleted when the session ends, so download anything you want to keep.

## 5. Reading a CSV file

A CSV is just text with commas:

```
student_id,city,hours_studied,hours_slept,attendance_pct,previous_score,final_score,passed
S001,Mumbai,0,4,89,67,23,False
S002,Delhi,8,8,87,50,66,True
```

First line = **column names**. Each other line = **one row** (one example).

```python
import urllib.request
url = "https://raw.githubusercontent.com/Nasruddinkhan/ai-road-map/main/datasets/students.csv"
urllib.request.urlretrieve(url, "students.csv")   # download it

import csv
with open("students.csv") as f:
    students = list(csv.DictReader(f))

len(students)   # 40
students[0]     # {'student_id': 'S001', 'city': 'Mumbai', 'hours_studied': '0', ...}
```

`csv.DictReader` turns each row into a **dictionary**, so you get exactly the **list of dictionaries** shape from Lesson 7.

### ⚠️ Everything in a CSV arrives as text

Look closely: `'hours_studied': '0'` has quotes. It's a string!

```python
first["hours_studied"] + "1"        # "01"  ← text joining, not maths!
int(first["hours_studied"]) + 1     # 1     ← convert first (Lesson 6)
```

So we convert the columns we need:

```python
for row in students:
    row["hours_studied"] = int(row["hours_studied"])
    row["final_score"] = int(row["final_score"])
    row["passed"] = row["passed"] == "True"   # text "True" → real True
```

This text-vs-number issue is one of the most common bugs with real data. (Pandas, in Lesson 12, does most of this conversion for you.)

## Worked example: 40 students, the Lesson 9 functions

```python
best_t, best_acc = None, 0
for t in range(0, 11):
    acc = accuracy(students, "hours_studied", t)
    if acc > best_acc:
        best_t, best_acc = t, acc
```

```
Students: 40
Average final score: 51.4
Highest: 82, lowest: 17
Passed: 20 of 40
Best rule on 40 students: hours_studied >= 5 (82.5% accurate)
```

Notice what changed from Lesson 9:

| | 6 students (typed in) | 40 students (from a file) |
|---|---|---|
| Best threshold | 4 hours | **5 hours** |
| Accuracy | 100% | **82.5%** |

With more, more realistic data, **one simple rule can't be perfect**: some students studied a lot and still failed, others studied little and passed. Real-world AI is like this. That's why later models combine **many features** (sleep, attendance, previous score) instead of just one.

## Try it yourself (25 min)

Open the notebook in Colab (button above) and add your own cells:

1. **math:** calculate the area of a circle with radius 7 using `math.pi` (area = π × r²), rounded to 2 decimals.
2. **random:** with `random.seed(1)`, simulate 10 dice rolls in a loop and store them in a list. What's the average?
3. **Your own file:** write a file `goals.txt` with 3 learning goals (one per line), then read it back and print each line with a number in front (`1. …`).
4. **Explore the CSV:** after loading `students.csv`, count how many students are from each city (hint: a dictionary of counts, Lesson 7 + Lesson 8).
5. **Another feature:** convert `attendance_pct` to `int` and use `accuracy()` to find the best attendance threshold (try `range(50, 101, 5)`). Is attendance a better or worse predictor than study hours?
6. **Fix the bug:** why does this give a `TypeError`? Fix it.

   ```python
   with open("students.csv") as f:
       rows = list(csv.DictReader(f))
   print(rows[0]["final_score"] + 10)
   ```

### My answers

| Task | My code | Output |
|---|---|---|
| Circle area | | |
| Dice rolls average | | |
| goals.txt | | |
| Students per city | | |
| Best attendance threshold and accuracy | | |
| Fixed bug | | |

## Go deeper (free)

**The official Python tutorial: "Reading and Writing Files"**.
👉 https://docs.python.org/3/tutorial/inputoutput.html#reading-and-writing-files

## Quick check

1. What does `import numpy as np` do?
2. What's the difference between the standard library and a third-party library?
3. What does the `"w"` mode do to a file that already exists?
4. Why use `with open(...) as f:`?
5. You read `"45"` from a CSV. What type is it, and how do you add 5 to it?
6. Why did the best rule's accuracy drop from 100% to 82.5% with the bigger dataset?

## Next time

**Lesson 11: NumPy, working with arrays of numbers** (doing maths on thousands of numbers at once, without loops).

---

<details>
<summary><b>Answers</b> (click to reveal)</summary>

1. Loads the NumPy library and lets you call it by the short nickname `np` (e.g. `np.mean(...)`).
2. The standard library comes built into Python (`math`, `csv`); third-party libraries must be installed (`pip install`), though Colab pre-installs the common AI ones.
3. It **replaces** it: the old content is erased.
4. It closes the file automatically when the block ends, even if there's an error.
5. A string (`str`). Convert first: `int("45") + 5` → `50`.
6. More, more varied data is more realistic: some students who studied a lot still failed and vice versa, so no single rule fits everyone.

</details>
