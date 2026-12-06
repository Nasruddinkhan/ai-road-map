# Lesson 8/48 · Phase 2: If-Statements and Loops

> **Why this matters:** So far your code ran top to bottom, once. Real programs **make decisions** ("if the email looks like spam, move it") and **repeat work** ("check every one of these 10,000 rows"). If-statements and loops are how. By the end of this lesson you'll write a tiny prediction "model" and measure its accuracy.

### ▶️ Run this lesson's code

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Nasruddinkhan/ai-road-map/blob/main/phase-2-python-for-ai/lesson-08-if-statements-and-loops/lesson_08_if_statements_and_loops.ipynb)

| Way | How |
|---|---|
| **Google Colab** (easiest) | Click **Open in Colab** above, then **Runtime → Run all**. Edit any cell and run it again. **File → Save a copy in Drive** keeps your changes. |
| **View on GitHub** | Open [`lesson_08_if_statements_and_loops.ipynb`](lesson_08_if_statements_and_loops.ipynb) to see the code and its output. |
| **GitHub Actions** | Repo **Actions** tab → **Run lesson code** → **Run workflow**, type `08`. |
| **Plain Python file** | [`lesson_08_if_statements_and_loops.py`](lesson_08_if_statements_and_loops.py) |

## The core idea

| Tool | What it does | Everyday version |
|---|---|---|
| **`if` / `elif` / `else`** | Choose what to do based on a condition | "**If** it's raining, take an umbrella, **else** wear sunglasses." |
| **`for` loop** | Do something **for each item** in a list | "**For each** plate in the sink, wash it." |
| **`while` loop** | Keep doing something **while** a condition is true | "**While** the tea isn't hot, keep heating." |

### ⚠️ Indentation matters in Python

The lines that belong to an `if` or a loop must be **indented** (pushed right by 4 spaces; Colab does it for you after the `:`).

```python
if temperature > 30:
    print("It's hot.")      # ← inside the if (indented)
    print("Drink water!")   # ← also inside
print("Done.")              # ← outside: always runs
```

Forget the `:` or the indentation and you get a `SyntaxError` or `IndentationError`.

## 1. Comparisons: True / False questions

| Operator | Meaning | `age = 20` | Result |
|---|---|---|---|
| `>` | greater than | `age > 18` | `True` |
| `<` | less than | `age < 18` | `False` |
| `>=` | greater than or equal | `age >= 20` | `True` |
| `<=` | less than or equal | `age <= 19` | `False` |
| `==` | equal to | `age == 20` | `True` |
| `!=` | not equal to | `age != 20` | `False` |

⚠️ **`=` vs `==`**: one `=` **stores** a value (Lesson 6), two `==` **compares** values. Mixing them up is the #1 beginner bug.

## 2. `if`, `elif`, `else`

```python
temperature = 34
if temperature > 30:
    print("It's hot. Drink water!")
else:
    print("Nice weather.")
```

For more than two choices, add `elif` ("else if"). Python checks from the top and runs **only the first** branch that's True:

```python
score = 72
if score >= 90:
    grade = "A"
elif score >= 75:
    grade = "B"
elif score >= 50:
    grade = "C"
else:
    grade = "Fail"
print(f"Score {score} -> grade {grade}")   # Score 72 -> grade C
```

### Combining conditions: `and`, `or`, `not`

| Keyword | True when… | Example |
|---|---|---|
| `and` | **both** are true | `hours_studied >= 4 and hours_slept >= 6` |
| `or` | **at least one** is true | `is_weekend or is_holiday` |
| `not` | flips True ↔ False | `not is_weekend` |

## 3. `for` loops

```python
cities = ["Delhi", "Mumbai", "Pune"]
for city in cities:
    print(f"Hello from {city}!")
```

```
Hello from Delhi!
Hello from Mumbai!
Hello from Pune!
```

Read it as: "take each item from `cities`, call it `city`, and run the indented code". `city` is a name you choose.

### `range()`: repeat a number of times

```python
for i in range(3):          # 0, 1, 2
    print("Repeat number", i)

for lesson in range(6, 9):  # 6, 7, 8 (stops BEFORE 9, like slicing)
    print(f"Lesson {lesson}")
```

### Pattern: build up a result

These two patterns appear in almost every data program:

```python
scores = [72, 85, 90, 64, 88]

# 1. Running total
total = 0
for s in scores:
    total += s              # short for: total = total + s
print(total)                # 399

# 2. Filter into a new list
high_scores = []
for s in scores:
    if s >= 80:
        high_scores.append(s)
print(high_scores)          # [85, 90, 88]
```

### Looping over a dictionary

```python
student = {"name": "Sara", "city": "Delhi", "age": 25}
for key, value in student.items():
    print(f"{key}: {value}")
```

## 4. `while` loops

```python
savings = 0
months = 0
while savings < 10000:
    savings += 1500
    months += 1
print(f"Saved {savings} in {months} months")   # Saved 10500 in 7 months
```

Use `while` when you **don't know in advance** how many repeats you need.

⚠️ If the condition never becomes False, the loop runs **forever** (an *infinite loop*). In Colab, click the ■ stop button on the cell to stop it.

## 5. `break` and `continue`

| Keyword | What it does |
|---|---|
| `break` | Leave the loop completely, right now |
| `continue` | Skip the rest of this round, go to the next item |

```python
for n in [3, 8, -1, 5]:
    if n < 0:
        print("Found a negative number, stopping.")
        break
    print(n)        # prints 3, 8, then stops
```

## Worked example: your first "model" and its accuracy 🎯

Remember the Lesson 2 student table, stored as a list of dictionaries in Lesson 7? Let's write a **rule** that predicts pass/fail, run it on **every** row with a loop, and count how often it's right.

```python
correct = 0
for row in students:
    # Our rule (the "model"): predict a pass if studied 4+ hours
    if row["hours_studied"] >= 4:
        prediction = True
    else:
        prediction = False

    if prediction == row["passed"]:
        correct += 1

accuracy = correct / len(students) * 100
print(f"Accuracy: {correct}/{len(students)} = {accuracy:.0f}%")
```

```
studied 1h -> predicted False, actual False (correct)
studied 2h -> predicted False, actual False (correct)
studied 5h -> predicted True, actual True (correct)
studied 6h -> predicted True, actual True (correct)
studied 8h -> predicted True, actual True (correct)
studied 3h -> predicted False, actual False (correct)
Accuracy: 6/6 = 100%
```

**What just happened, in AI terms:**

| What you did | AI name for it |
|---|---|
| Wrote the rule `hours_studied >= 4` | A **model** (here, written by a human) |
| Ran it on every row | Making **predictions** |
| Compared predictions with the `passed` column | Checking against the **labels** |
| `correct / total` | **Accuracy**, the most common score for classification |

Two things to notice:

1. **In machine learning, the computer finds the rule (`>= 4`) itself** from the data (Lesson 2). In Phase 4 scikit-learn will do exactly that, often with an `if`-style rule called a **decision tree** (Lesson 25).
2. **100% is suspicious!** We tested the rule on the *same* data we used to invent it. A fair test uses **new** data the rule has never seen. That's called a train/test split (Lesson 23).

## Try it yourself (25 min)

Open the notebook in Colab (button above) and add your own cells:

1. **Ticket price:** make a variable `age`. Print `"Child: ₹100"` if under 12, `"Senior: ₹120"` if 60 or over, otherwise `"Adult: ₹200"`. Test it with 3 different ages.
2. **Loop a list:** make a list of 5 foods you like and print `"I like …"` for each one.
3. **Even numbers:** use `range()` and `%` (Lesson 6) to print all even numbers from 1 to 20.
4. **Filter:** from `temps = [28, 35, 31, 25, 38, 30]`, build a new list of the hot days (above 30), and count them.
5. **Savings goal:** with a `while` loop, how many months does it take to save ₹50,000 if you save ₹3,500 a month?
6. **Improve the model:** in the worked example, change the rule to use **sleep** (e.g. `hours_slept >= 7`). What accuracy do you get? Which feature is more useful?
7. **Fix the errors:**

   ```python
   x = 10
   if x = 10
   print("ten")
   ```

### My answers

| Task | My code | Output |
|---|---|---|
| Ticket price | | |
| Foods I like | | |
| Even numbers | | |
| Hot days | | |
| Savings goal | | |
| Sleep rule accuracy, and which feature is better | | |
| Fixed errors | | |

## Go deeper (free)

**The official Python tutorial: "More Control Flow Tools"** covers `if`, `for`, `range()`, `break` and `continue` with short examples.
👉 https://docs.python.org/3/tutorial/controlflow.html

## Quick check

1. What's the difference between `=` and `==`?
2. `score = 80`. Which branch runs: `if score >= 90`, `elif score >= 75`, or `else`?
3. What numbers does `range(2, 6)` give?
4. When would you use a `while` loop instead of a `for` loop?
5. What's the difference between `break` and `continue`?
6. Our rule scored 100% accuracy. Why shouldn't we trust that number yet?

## Next time

**Lesson 9: Functions** (packaging code you can reuse, like turning our pass/fail rule into `predict(row)`).

---

<details>
<summary><b>Answers</b> (click to reveal)</summary>

1. `=` stores a value in a variable; `==` compares two values and gives `True` or `False`.
2. The `elif score >= 75` branch (80 is not ≥ 90, but it is ≥ 75).
3. `2, 3, 4, 5` (it stops before 6).
4. When you don't know in advance how many repeats you need, e.g. "keep saving until I reach ₹10,000".
5. `break` leaves the loop completely; `continue` skips only the current item and carries on with the next.
6. We tested the rule on the same data we used to create it. A fair test needs new data the rule hasn't seen (a train/test split).

</details>
