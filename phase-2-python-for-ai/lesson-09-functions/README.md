# Lesson 9/48 · Phase 2: Functions

> **Why this matters:** In Lesson 8 you wrote the pass/fail rule and the accuracy check as one long block. If you wanted to test a different rule, you'd copy and paste the whole thing. **Functions** let you write code **once**, give it a name, and reuse it anywhere. Every AI library you'll use (NumPy, Pandas, scikit-learn, PyTorch) is a big collection of functions.

### ▶️ Run this lesson's code

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Nasruddinkhan/ai-road-map/blob/main/phase-2-python-for-ai/lesson-09-functions/lesson_09_functions.ipynb)

| Way | How |
|---|---|
| **Google Colab** (easiest) | Click **Open in Colab** above, then **Runtime → Run all**. Edit any cell and run it again. **File → Save a copy in Drive** keeps your changes. |
| **View on GitHub** | Open [`lesson_09_functions.ipynb`](lesson_09_functions.ipynb) to see the code and its output. |
| **GitHub Actions** | Repo **Actions** tab → **Run lesson code** → **Run workflow**, type `09`. |
| **Plain Python file** | [`lesson_09_functions.py`](lesson_09_functions.py) |

## The core idea

A **function** is a named, reusable recipe:

```
           ┌────────────────────────┐
 input ──► │  function: add_tax     │ ──► output
 (600)     │  price × 1.18          │     (708.0)
           └────────────────────────┘
```

| Word | Meaning | In `def add_tax(price): return price * 1.18` |
|---|---|---|
| **define** | Create the function | `def` |
| **name** | What you call it | `add_tax` |
| **parameter** | The input it expects | `price` |
| **body** | The indented code that does the work | `return price * 1.18` |
| **return** | The result it hands back | `price * 1.18` |
| **call** | Use the function | `add_tax(600)` |
| **argument** | The actual value you pass in | `600` |

### Everyday analogy: a juice machine 🧃

Put in oranges (input), press the button (call), get orange juice (return value). You don't rebuild the machine each morning; you just use it again. And you can put in mangoes instead (a different argument) and get mango juice.

You've used functions since Lesson 5: `print()`, `len()`, `sum()`, `max()`, `round()`, `type()`. Now you'll make your own.

## 1. Define and call a function

```python
def say_hello():
    print("Hello, AI learner!")

say_hello()    # call it
say_hello()    # and again
```

- `def` + name + `()` + `:` starts the definition.
- The body is **indented**, just like `if` and loops (Lesson 8).
- Defining a function does nothing on its own. It only runs when you **call** it.

## 2. Parameters: input

```python
def greet(name):
    print(f"Hello, {name}!")

greet("Sara")   # Hello, Sara!
greet("Ali")    # Hello, Ali!
```

## 3. `return`: output

```python
def add_tax(price):
    return price * 1.18

bill = add_tax(600)
print(bill)                # 708.0
print(add_tax(100) + 50)   # 168.0
```

`return` sends a value **back** to where the function was called, so you can store it or use it in more maths. The function stops as soon as it hits `return`.

### ⚠️ `print` vs `return` (a classic beginner mix-up)

```python
def double_print(x):
    print(x * 2)      # shows it on screen, gives nothing back

def double_return(x):
    return x * 2      # gives the value back

a = double_print(5)   # shows 10
b = double_return(5)  # shows nothing
print(a)              # None  ← nothing came back!
print(b)              # 10
```

| | `print` | `return` |
|---|---|---|
| Shows on screen? | Yes | No |
| Can you use the value later? | No (`None`) | Yes |
| Use it for… | Messages for humans | Results for your code |

**Rule of thumb:** functions that *calculate* something should `return` it.

## 4. Several parameters and defaults

```python
def final_price(price, discount_pct=0, tax_pct=18):
    after_discount = price * (1 - discount_pct / 100)
    return round(after_discount * (1 + tax_pct / 100), 2)

final_price(800)                                # 944.0  (uses the defaults)
final_price(800, 25)                            # 708.0  (the Lesson 4 shirt!)
final_price(800, discount_pct=25, tax_pct=5)    # 630.0  (named arguments)
```

- `discount_pct=0` is a **default**: used when you don't pass that argument.
- **Named arguments** (`tax_pct=5`) make calls easier to read. You'll see them everywhere in AI libraries, e.g. `train_test_split(X, y, test_size=0.2)`.

## 5. Returning several values

```python
def min_max_avg(numbers):
    return min(numbers), max(numbers), sum(numbers) / len(numbers)

low, high, avg = min_max_avg([72, 85, 90, 64, 88])
print(f"Lowest {low}, highest {high}, average {avg:.1f}")
# Lowest 64, highest 90, average 79.8
```

## 6. Docstrings and scope

```python
def celsius_to_fahrenheit(c):
    """Convert a temperature from Celsius to Fahrenheit."""
    return c * 9 / 5 + 32

help(celsius_to_fahrenheit)   # shows your docstring
```

- A **docstring** (the `"""text"""` on the first line) explains what the function does. `help()` shows it. Library functions have docstrings too: try `help(len)`.
- **Scope:** variables created *inside* a function are **local**; they disappear when it finishes. Using one outside gives `NameError`.

## Worked example: `predict()` and `accuracy()` 🎯

Here is Lesson 8's pass/fail code, turned into two reusable functions:

```python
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
```

Now testing any rule is **one line**:

```python
accuracy(students, "hours_studied", 4)   # 100.0
accuracy(students, "hours_slept", 7)     # 66.7
```

And because it's so easy, we can let the computer **try every threshold and keep the best**:

```python
best_threshold, best_acc = None, 0
for t in range(0, 11):
    acc = accuracy(students, "hours_studied", t)
    if acc > best_acc:
        best_threshold, best_acc = t, acc
print(f"Best rule found: hours_studied >= {best_threshold} ({best_acc:.0f}% accurate)")
```

```
  threshold  0:  50.0%
  threshold  1:  50.0%
  threshold  2:  66.7%
  threshold  3:  83.3%
  threshold  4: 100.0%
  threshold  5: 100.0%
  threshold  6:  83.3%
  ...
Best rule found: hours_studied >= 4 (100% accurate)
```

🎉 **This is a tiny version of machine learning.** In Lesson 8 *you* picked the number 4. Here the **computer searched for it** by trying options and measuring accuracy. A decision tree (Lesson 25) does exactly this, just over many features and thresholds at once.

## Try it yourself (25 min)

Open the notebook in Colab (button above) and add your own cells:

1. **Area:** write `rectangle_area(width, height)` that **returns** the area. Call it for a 5 × 3 room.
2. **Even or odd:** write `is_even(n)` that returns `True` or `False`. Test it on 4 and 7.
3. **Grade:** turn the Lesson 8 grading `if`/`elif` into `get_grade(score)` that returns `"A"`, `"B"`, `"C"` or `"Fail"`. Use a loop to grade every score in `[95, 80, 62, 40]`.
4. **Defaults:** write `bmi(weight_kg, height_m=1.70)` that returns `weight / height²`, rounded to 1 decimal. Call it with and without the height.
5. **Best sleep rule:** use the `accuracy()` function to find the best threshold for `"hours_slept"`. Is it better or worse than the best study rule?
6. **Fix the bug:** why does this print `None`? Fix it.

   ```python
   def square(x):
       print(x * x)

   result = square(4)
   print(result)
   ```

### My answers

| Task | My code | Output |
|---|---|---|
| rectangle_area | | |
| is_even | | |
| get_grade + loop | | |
| bmi with defaults | | |
| Best sleep threshold and accuracy | | |
| Fixed bug | | |

## Go deeper (free)

**The official Python tutorial: "Defining Functions"** covers parameters, defaults and docstrings.
👉 https://docs.python.org/3/tutorial/controlflow.html#defining-functions

## Quick check

1. What keyword starts a function definition?
2. What's the difference between a **parameter** and an **argument**?
3. A function has no `return`. What does calling it give back?
4. In `def area(w, h=2):`, what is `area(5)`?
5. Why is it useful that `accuracy()` takes `feature` and `threshold` as parameters?

## Next time

**Lesson 10: Using libraries and reading files** (borrowing other people's functions, and loading data from files).

---

<details>
<summary><b>Answers</b> (click to reveal)</summary>

1. `def`.
2. A **parameter** is the name in the definition (`price`); an **argument** is the actual value you pass when calling (`600`).
3. `None`.
4. `10` (`h` uses its default of 2, so 5 × 2).
5. You can test any rule without rewriting code, and even loop over many thresholds to let the computer find the best one, a tiny version of training a model.

</details>
