# Lesson 12/48 · Phase 2: Pandas: Loading and Exploring Tables of Data

> **Why this matters:** Almost every AI project starts the same way: load a table of data and **get to know it** before building anything. Pandas is the tool for that. Think of it as **Excel inside Python**: rows, columns, filters, sorting and summaries, but scriptable and able to handle millions of rows.

### ▶️ Run this lesson's code

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Nasruddinkhan/ai-road-map/blob/main/phase-2-python-for-ai/lesson-12-pandas-loading-and-exploring-tables-of-data/lesson_12_pandas_exploring.ipynb)

| Way | How |
|---|---|
| **Google Colab** (easiest) | Click **Open in Colab** above, then **Runtime → Run all**. Edit any cell and run it again. **File → Save a copy in Drive** keeps your changes. |
| **View on GitHub** | Open [`lesson_12_pandas_exploring.ipynb`](lesson_12_pandas_exploring.ipynb) to see the code and its output. |
| **GitHub Actions** | Repo **Actions** tab → **Run lesson code** → **Run workflow**, type `12`. |
| **Plain Python file** | [`lesson_12_pandas_exploring.py`](lesson_12_pandas_exploring.py) |

📊 **Dataset:** [`datasets/students.csv`](../../datasets/students.csv), the same 40 students as Lesson 10.

## The core idea

| Pandas word | What it is | Excel equivalent |
|---|---|---|
| **DataFrame** (`df`) | A whole table: rows × columns | A sheet |
| **Series** | One column | A column |
| **Index** | The row labels (0, 1, 2, …) | Row numbers |
| **dtype** | The type of a column (`int64`, `float64`, `bool`, text) | Cell format |

```
                 columns →
          student_id   city    hours_studied  ...  final_score  passed
index ↓
   0         S001     Mumbai         0                  23       False
   1         S002     Delhi          8                  66       True
   2         S003     Delhi          7                  60       True
            └─────────────── a DataFrame ───────────────┘
                            df["final_score"] is a Series ↑
```

Under the hood, each column is a **NumPy array** (Lesson 11), so masks and fast maths all still work. Pandas adds column **names**, mixed column types and lots of handy functions.

## 1. Load the data

```python
import pandas as pd

url = "https://raw.githubusercontent.com/Nasruddinkhan/ai-road-map/main/datasets/students.csv"
df = pd.read_csv(url)
df.head()
```

One line replaces all of Lesson 10's download + `csv.DictReader` + type-conversion loop. Pandas even **guesses the types**: numbers become `int64`, `True`/`False` becomes `bool`.

`pd.read_csv` also reads local files (`pd.read_csv("students.csv")`), and `pd.read_excel(...)` reads Excel files.

💡 In Colab, a DataFrame on the **last line** of a cell shows as a nice table. You don't need `print()`.

## 2. The first-look checklist ✅

Run these on **every** new dataset:

| Code | Tells you |
|---|---|
| `df.head()` / `df.tail(3)` | What the rows look like |
| `df.sample(3)` | Random rows (catches surprises in the middle) |
| `df.shape` | `(40, 8)`: 40 rows, 8 columns |
| `df.columns` | Column names |
| `df.dtypes` | Each column's type |
| `df.info()` | Types **and** how many values are filled in per column (spots missing data!) |
| `df.describe()` | Count, mean, std, min, quartiles and max for every number column |

```
       hours_studied  hours_slept  attendance_pct  previous_score  final_score
count           40.0         40.0            40.0            40.0         40.0
mean             5.4          6.6            80.2            56.5         51.4
min              0.0          4.0            60.0            34.0         17.0
50%              5.0          6.0            82.0            55.5         50.0
max             10.0          9.0            98.0            84.0         82.0
```

`describe()` is where you'd notice something odd, like a negative age or a score of 999. (Text columns show as `object` or `str` depending on your Pandas version; both mean "text".)

## 3. Select columns

```python
df["final_score"]                                  # one column → a Series
df[["student_id", "hours_studied", "final_score"]] # several → a DataFrame (note the double [[ ]])
df["final_score"].mean()                           # 51.4
```

## 4. Filter rows

Exactly the boolean-mask idea from NumPy:

```python
df[df["final_score"] >= 70]          # 5 students
```

Combine conditions with `&` (and) and `|` (or), and put **brackets around each condition**:

```python
df[(df["city"] == "Delhi") & (df["hours_studied"] >= 7)]
```

⚠️ Use `&` and `|`, not `and`/`or`, inside Pandas filters. Forgetting the brackets is a very common error.

## 5. Sort, count and group

```python
df.sort_values("final_score", ascending=False).head(5)   # top 5
df["city"].value_counts()                                 # rows per city
```

**`groupby`** answers "what's the average X for each Y?", one of the most useful questions in data analysis:

```python
df.groupby("passed")[["hours_studied", "hours_slept", "attendance_pct"]].mean()
```

```
        hours_studied  hours_slept  attendance_pct
passed
False             3.2          6.2            80.0
True              7.5          6.9            80.4
```

In one line you can see students who passed studied **more than twice as much**, but their attendance was about the same.

## 6. Add columns

```python
df["total_hours"] = df["hours_studied"] + df["hours_slept"]

df["grade"] = pd.cut(df["final_score"], bins=[0, 49, 64, 79, 100],
                     labels=["Fail", "C", "B", "A"])
```

`pd.cut` sorts numbers into ranges, replacing the whole `if`/`elif` grading chain from Lesson 8.

## 7. `.loc`: rows **and** columns together

```python
df.loc[0]                                                   # row with index 0
df.loc[df["grade"] == "A", ["student_id", "city", "final_score"]]
```

Read it as `df.loc[which rows, which columns]`.

## Worked example: which feature predicts passing best? 🎯

Using the Lesson 9 idea (try every threshold, keep the best), now in Pandas:

```python
for feature in ["hours_studied", "hours_slept", "attendance_pct", "previous_score"]:
    t, acc = best_rule(df, feature)
    print(f"{feature:15s} >= {t:3d}  ->  {acc:.1f}% accurate")
```

```
hours_studied   >=   5  ->  82.5% accurate
hours_slept     >=   5  ->  60.0% accurate
attendance_pct  >=  82  ->  62.5% accurate
previous_score  >=  54  ->  70.0% accurate
```

A second view: **correlation** (`df.corr()`) measures how strongly two columns move together, from −1 to +1:

```
final_score       1.00
hours_studied     0.82   ← strong
hours_slept       0.28
previous_score    0.16
attendance_pct    0.07   ← almost none
```

Both views agree: **study hours matter most**. This step, exploring which features relate to the label, is a real part of every ML project, and it's called **exploratory data analysis (EDA)**. You'll do a full one in Lesson 15.

## Try it yourself (30 min)

Open the notebook in Colab (button above) and add your own cells:

1. **First look:** load `students.csv` and run the whole first-look checklist. Write down the number of rows, columns, and the average `hours_slept`.
2. **Filter:** show the students who studied **3 hours or less** but still **passed**. How many are there?
3. **Sort:** show the 5 students with the **lowest** `attendance_pct`.
4. **Group:** average `final_score` per `city`. Which city is top? Is it a fair comparison? (Hint: `value_counts()` on `city`; Jaipur has only 3 students.)
5. **New column:** add `sleep_ok`, which is `True` when `hours_slept >= 7`. What's the pass rate (mean of `passed`) for `sleep_ok == True` vs `False`?
6. **Your question:** ask one question of your own about this data and answer it with Pandas.

### My answers

| Task | My code | Answer |
|---|---|---|
| Rows, columns, average sleep | | |
| Low study but passed | | |
| 5 lowest attendance | | |
| Top city, and is it fair? | | |
| Pass rate by sleep_ok | | |
| My question and answer | | |

## Go deeper (free)

**"10 minutes to pandas"**, the official quick tour.
👉 https://pandas.pydata.org/docs/user_guide/10min.html

## Quick check

1. What's the difference between a DataFrame and a Series?
2. Which method tells you how many values are filled in per column?
3. What's wrong with `df[df["age"] > 18 and df["city"] == "Pune"]`?
4. What does `df.groupby("city")["final_score"].mean()` give you?
5. Why do we look at data (EDA) before building a model?

## Next time

**Lesson 13: Pandas, cleaning data** (missing values, duplicates, wrong types, messy text: real data is never this tidy).

---

<details>
<summary><b>Answers</b> (click to reveal)</summary>

1. A DataFrame is the whole table; a Series is one column.
2. `df.info()` (the "Non-Null Count").
3. Use `&` instead of `and`, with brackets: `df[(df["age"] > 18) & (df["city"] == "Pune")]`.
4. The average final score for each city.
5. To understand the data, spot problems (missing or strange values), and see which features relate to the label before choosing a model.

</details>
