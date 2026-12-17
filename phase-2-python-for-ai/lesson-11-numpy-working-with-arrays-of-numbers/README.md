# Lesson 11/48 · Phase 2: NumPy: Working with Arrays of Numbers

> **Why this matters:** AI is maths on huge piles of numbers: a photo is millions of pixel values, a dataset is thousands of rows, a neural network is millions of weights. Plain Python lists and loops are far too slow for that. **NumPy** does maths on whole arrays at once, in fast compiled code. Pandas, scikit-learn and PyTorch are all built on its ideas.

### ▶️ Run this lesson's code

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Nasruddinkhan/ai-road-map/blob/main/phase-2-python-for-ai/lesson-11-numpy-working-with-arrays-of-numbers/lesson_11_numpy.ipynb)

| Way | How |
|---|---|
| **Google Colab** (easiest) | Click **Open in Colab** above, then **Runtime → Run all**. Edit any cell and run it again. **File → Save a copy in Drive** keeps your changes. |
| **View on GitHub** | Open [`lesson_11_numpy.ipynb`](lesson_11_numpy.ipynb) to see the code and its output. |
| **GitHub Actions** | Repo **Actions** tab → **Run lesson code** → **Run workflow**, type `11`. |
| **Plain Python file** | [`lesson_11_numpy.py`](lesson_11_numpy.py) |

## The core idea

A NumPy **array** looks like a list, but:

| | Python list | NumPy array |
|---|---|---|
| Item types | Can mix (`["Sara", 25, True]`) | **All the same type** (all numbers) |
| `+ 5` to every item | Needs a loop | `scores + 5` |
| Speed on big data | Slow | Often **10–100× faster** |
| Tables (rows × columns) | Lists inside lists, awkward | Built in: **2D arrays** |

The big idea is **vectorisation**: write the maths once, NumPy applies it to every item.

### Everyday analogy: a stamp vs a pen ✍️

Marking "PAID" on 1,000 invoices with a pen means writing it 1,000 times (a loop). NumPy is a **stamp that covers all 1,000 at once**.

## 1. Create an array

```python
import numpy as np

scores = np.array([72, 85, 90, 64, 88])
print(scores)         # [72 85 90 64 88]  ← no commas: that's how you spot an array
print(scores.dtype)   # int64
```

## 2. Maths on the whole array (no loop!)

```python
scores + 5      # [77 90 95 69 93]
scores * 2      # [144 170 180 128 176]
scores / 100    # [0.72 0.85 0.9  0.64 0.88]
```

Two arrays of the same length combine **item by item**:

```python
prices = np.array([40, 25, 120, 90])
quantities = np.array([2, 3, 1, 2])
prices * quantities           # [ 80  75 120 180]
(prices * quantities).sum()   # 455  ← the whole bill in one line
```

⚠️ With plain lists, `[1, 2] * 2` gives `[1, 2, 1, 2]` (repeats the list!). With arrays it gives `[2 4]`.

## 3. Summary statistics

| Code | Result | Meaning |
|---|---|---|
| `scores.sum()` | `399` | Total |
| `scores.mean()` | `79.8` | Average |
| `scores.min()` / `.max()` | `64` / `90` | Smallest / largest |
| `np.median(scores)` | `85.0` | Middle value |
| `scores.std()` | `10.09` | How spread out the values are (Lesson 17) |
| `scores.argmax()` | `2` | **Position** of the largest value |

## 4. Boolean masks: filter without a loop

```python
scores >= 80               # [False  True  True False  True]
scores[scores >= 80]       # [85 90 88]   ← keep only the True positions
(scores >= 80).sum()       # 3            ← True counts as 1
```

Compare with Lesson 8, where filtering needed a loop, an `if` and `.append()`. You'll use masks constantly in Pandas (Lesson 12).

## 5. 2D arrays: tables

```python
# rows = students, columns = [hours_studied, hours_slept]
X = np.array([
    [1, 4],
    [2, 8],
    [5, 7],
    [6, 5],
    [8, 8],
    [3, 6],
])
X.shape     # (6, 2) → 6 rows, 2 columns
```

```
             col 0   col 1
           studied   slept
  row 0 →  [  1,      4  ]
  row 1 →  [  2,      8  ]
  row 2 →  [  5,      7  ]   ← X[2, 1] = 7
   ...
```

| Code | Gets | Result |
|---|---|---|
| `X[0]` | Row 0 | `[1 4]` |
| `X[:, 0]` | Column 0, **all** rows (`:` = "everything") | `[1 2 5 6 8 3]` |
| `X[2, 1]` | Row 2, column 1 | `7` |

The name `X` isn't random: in machine learning, **`X` is the table of features** and **`y` is the labels**. You'll see `model.fit(X, y)` in Lesson 22.

### `axis`: which direction to summarise

```python
X.mean(axis=0)   # down the columns → average per feature: [4.17 6.33]
X.sum(axis=1)    # across the rows  → total per student:   [ 5 10 12 11 16  9]
```

**Memory trick:** `axis=0` squashes the **rows** together (one answer per column); `axis=1` squashes the **columns** (one answer per row).

## 6. Making arrays quickly

| Code | Result |
|---|---|
| `np.arange(0, 10, 2)` | `[0 2 4 6 8]` (like `range`) |
| `np.linspace(0, 1, 5)` | `[0. 0.25 0.5 0.75 1.]` (5 evenly spaced) |
| `np.zeros(3)` | `[0. 0. 0.]` |
| `np.ones((2, 3))` | a 2 × 3 table of 1s |
| `np.random.default_rng(42).integers(1, 7, size=10)` | 10 repeatable dice rolls |

## 7. Speed

The notebook doubles and adds up **one million numbers**, once with a loop and once with NumPy. Same answer; NumPy is many times faster. On data with millions of values, that's the difference between seconds and hours.

## Worked example: the pass/fail model in one line 🎯

Lessons 8 and 9 needed a loop to predict and score. With NumPy:

```python
hours_studied = X[:, 0]
passed = np.array([False, False, True, True, True, False])

predictions = hours_studied >= 4              # predict for everyone at once
accuracy = (predictions == passed).mean() * 100
print(f"Accuracy: {accuracy:.0f}%")           # Accuracy: 100%
```

How the accuracy line works:

```
predictions          [False False  True  True  True False]
passed               [False False  True  True  True False]
predictions == passed [ True  True  True  True  True  True]
.mean()  → fraction of True values → 1.0 → × 100 → 100%
```

This "compare, then take the mean" trick is exactly how real ML libraries compute accuracy.

## Try it yourself (25 min)

Open the notebook in Colab (button above) and add your own cells:

1. **Temperatures:** make an array of 7 daily temperatures in °C. Convert them **all** to °F in one line (`c * 9 / 5 + 32`). Print the average and the hottest day's position (`argmax`).
2. **Shopping bill:** arrays of 5 prices and 5 quantities. Print the cost per item and the total.
3. **Mask:** from `marks = np.array([35, 67, 82, 45, 91, 58, 73])`, print only the passing marks (≥ 50), and how many passed.
4. **2D:** using `X` from the lesson, print the **sleep** column, and the average sleep.
5. **Normalise:** scale `scores` to be between 0 and 1 with `(scores - scores.min()) / (scores.max() - scores.min())`. (ML models often need this; it's called **min-max scaling**, Lesson 27.)
6. **Sleep rule:** with the mask trick, find the best `hours_slept` threshold (column 1 of `X`).

### My answers

| Task | My code | Output |
|---|---|---|
| Temperatures in °F, average, hottest day | | |
| Shopping bill | | |
| Passing marks and count | | |
| Sleep column and average | | |
| Min-max scaled scores | | |
| Best sleep threshold | | |

## Go deeper (free)

**"NumPy: the absolute basics for beginners"**, the official guide.
👉 https://numpy.org/doc/stable/user/absolute_beginners.html

## Quick check

1. What's the main difference between a list and a NumPy array?
2. What does `np.array([1, 2, 3]) * 2` give? And `[1, 2, 3] * 2`?
3. What does `scores[scores > 70]` do?
4. `X.shape` is `(100, 3)`. How many rows and columns? What does `X[:, 2]` get?
5. What does `axis=0` mean in `X.mean(axis=0)`?
6. How does `(predictions == labels).mean()` calculate accuracy?

## Next time

**Lesson 12: Pandas, loading and exploring tables of data** (NumPy with column names, and much more).

---

<details>
<summary><b>Answers</b> (click to reveal)</summary>

1. All items in an array have the same type, and you can do maths on the whole array at once (fast, no loop).
2. `[2 4 6]`. The list version repeats the list: `[1, 2, 3, 1, 2, 3]`.
3. Keeps only the scores above 70 (a boolean mask).
4. 100 rows, 3 columns. `X[:, 2]` gets the third column for every row.
5. Summarise down the rows, giving one result **per column**.
6. The comparison gives `True` where the prediction is right; `True` counts as 1 and `False` as 0, so the mean is the fraction correct.

</details>
