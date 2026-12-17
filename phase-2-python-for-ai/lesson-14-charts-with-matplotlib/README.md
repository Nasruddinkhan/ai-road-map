# Lesson 14/48 · Phase 2: Charts with Matplotlib

> **Why this matters:** A table of 40 rows hides its patterns; a chart shows them in a second. In AI you'll chart data **before** modelling (to understand it), **during** training (to watch the error go down), and **after** (to explain results to others). Matplotlib is Python's standard charting library.

### ▶️ Run this lesson's code

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Nasruddinkhan/ai-road-map/blob/main/phase-2-python-for-ai/lesson-14-charts-with-matplotlib/lesson_14_matplotlib.ipynb)

| Way | How |
|---|---|
| **Google Colab** (easiest) | Click **Open in Colab** above, then **Runtime → Run all**. Edit any cell and run it again. **File → Save a copy in Drive** keeps your changes. |
| **View on GitHub** | Open [`lesson_14_matplotlib.ipynb`](lesson_14_matplotlib.ipynb) to see the code **and all 9 charts**. |
| **GitHub Actions** | Repo **Actions** tab → **Run lesson code** → **Run workflow**, type `14`. (It checks the code runs; to *see* charts, use Colab or the notebook.) |
| **Plain Python file** | [`lesson_14_matplotlib.py`](lesson_14_matplotlib.py) |

📊 **Dataset:** [`datasets/students.csv`](../../datasets/students.csv), the same 40 students as Lessons 10 and 12.

## The core idea: pick the chart for the question

| Question | Chart | Code |
|---|---|---|
| How does something **change over time**? | **Line** | `plt.plot(x, y)` |
| How do **categories compare**? | **Bar** | `plt.bar(names, values)` |
| How are values **spread out**? | **Histogram** | `plt.hist(values)` |
| Are **two numbers related**? | **Scatter** | `plt.scatter(x, y)` |

### The recipe for every chart

```python
import matplotlib.pyplot as plt

plt.figure(figsize=(7, 4))   # 1. (optional) set the size: width, height
plt.plot(x, y)               # 2. draw
plt.title("...")             # 3. label: title,
plt.xlabel("...")            #    x-axis,
plt.ylabel("...")            #    y-axis
plt.show()                   # 4. show it
```

**A chart without labels is a puzzle.** Always add a title and axis labels (with units).

## 1. Line chart: change over time

```python
months = [1, 2, 3, 4, 5, 6, 7]
savings = [1500, 3000, 4500, 6000, 7500, 9000, 10500]   # the Lesson 8 savings loop

plt.plot(months, savings, marker="o", color="tab:green", label="Saving ₹1,500/month")
plt.axhline(10000, color="tab:red", linestyle="--", label="Goal: ₹10,000")
plt.legend()
plt.grid(alpha=0.3)
```

![Savings line chart](images/savings.png)

| Option | Does |
|---|---|
| `marker="o"` | Dot on each point |
| `color="tab:green"` | Colour (`tab:blue`, `tab:orange`, `tab:red`, …) |
| `linestyle="--"` | Dashed line |
| `label="..."` + `plt.legend()` | A key explaining each line |
| `plt.axhline(y)` / `plt.axvline(x)` | Horizontal / vertical reference line |
| `plt.grid(alpha=0.3)` | Faint background grid |

📈 You'll see this exact chart shape in Lesson 20, where the line is the model's **error going down** while it trains.

## 2. Bar chart: compare categories

```python
city_counts = df["city"].value_counts()
plt.bar(city_counts.index, city_counts.values)
```

Shows at a glance that Jaipur has only 3 students, so its average score (Lesson 12) isn't very reliable.

## 3. Histogram: the shape of the data

```python
plt.hist(df["final_score"], bins=10, edgecolor="white")
plt.axvline(50, color="tab:red", linestyle="--", label="Pass mark (50)")
```

A histogram puts values into **bins** (ranges) and counts how many fall in each. It answers: where are most values? Are there extremes? Is it lopsided? You'll go deeper on these shapes (distributions) in Lesson 17.

## 4. Scatter plot: are two things related?

```python
plt.scatter(df["hours_studied"], df["final_score"])
```

Each dot is one student. The dots rise from left to right: **more study, higher score**. That's the 0.82 correlation from Lesson 12, now visible.

### Colour by the label: see the model 🎯

This chart is the most "AI" one in the lesson:

```python
passed = df[df["passed"]]
failed = df[~df["passed"]]
plt.scatter(passed["hours_studied"], passed["hours_slept"], color="tab:green", label="Passed")
plt.scatter(failed["hours_studied"], failed["hours_slept"], color="tab:red", label="Failed", marker="x")
plt.axvline(4.5, color="gray", linestyle="--", label="Rule: studied ≥ 5h")
```

![Scatter plot coloured by pass/fail](images/pass_fail_scatter.png)

- Each axis is a **feature**; the colour is the **label**.
- The dashed line is our rule from Lessons 9 to 12. Green dots are mostly right of it, red mostly left.
- The **mistakes are visible**: red ✕ on the right (studied a lot, still failed), green on the left.
- A machine-learning classifier's job is to find the **best dividing line** (or curve) between the colours. That's exactly what logistic regression (Lesson 24) and decision trees (Lesson 25) do.

(Some dots overlap because hours are whole numbers, so there are more students than visible dots.)

## 5. Several charts at once: subplots

```python
fig, axes = plt.subplots(1, 3, figsize=(13, 4))   # 1 row, 3 charts
axes[0].hist(df["hours_studied"])
axes[0].set_title("Hours studied")                # note: set_title, not title
axes[1].hist(df["hours_slept"])
axes[2].bar(["Failed", "Passed"], avg_by_pass.values)
plt.tight_layout()                                # stop labels overlapping
plt.show()
```

## 6. Shortcut: charts straight from Pandas

```python
df.groupby("city")["final_score"].mean().sort_values().plot(kind="barh", title="Average final score by city")
```

Pandas uses Matplotlib behind the scenes. `kind` can be `"line"`, `"bar"`, `"barh"`, `"hist"`, `"scatter"`, …

## 7. Save a chart

```python
plt.savefig("study_vs_score.png", dpi=150, bbox_inches="tight")   # before plt.show()!
```

Use it in reports, slides, or your GitHub portfolio (Lesson 47). In Colab, find the file in the 📁 panel and download it.

## Try it yourself (30 min)

Open the notebook in Colab (button above) and add your own cells:

1. **Line:** chart your own (or made-up) study minutes for 7 days. Add a dashed line for your daily goal.
2. **Bar:** using `df`, a bar chart of **how many students passed vs failed**.
3. **Histogram:** chart `attendance_pct` with 8 bins. Where are most students?
4. **Scatter:** `attendance_pct` vs `final_score`. Does attendance look related to the score? Compare with the 0.07 correlation from Lesson 12.
5. **Colour by label:** remake the pass/fail scatter with `previous_score` on the x-axis instead of hours studied. Is it easier or harder to separate the colours?
6. **Café data:** load your cleaned café data from Lesson 13 and make a bar chart of total revenue per city. Save it as a PNG.

### My answers

| Task | What the chart showed |
|---|---|
| My study minutes | |
| Passed vs failed | |
| Attendance histogram | |
| Attendance vs score | |
| Previous score, coloured | |
| Café revenue per city | |

## Go deeper (free)

**Matplotlib "Quick start guide"**, the official introduction.
👉 https://matplotlib.org/stable/users/explain/quick_start.html

## Quick check

1. Which chart would you use to show how a model's error changes over 100 training steps?
2. Which chart shows how exam scores are spread out?
3. What does each dot in a scatter plot represent in our student example?
4. Why colour the dots by `passed`?
5. Why must `plt.savefig()` come before `plt.show()`?

## Next time

**Lesson 15: Mini-project, explore a real dataset** (everything from Phase 2 together, on 344 real penguins 🐧).

---

<details>
<summary><b>Answers</b> (click to reveal)</summary>

1. A line chart.
2. A histogram.
3. One student (one row of the data).
4. To see whether the features separate passed from failed students, and where a dividing rule would make mistakes. That's what a classifier learns.
5. `plt.show()` displays and then clears the figure, so saving afterwards gives an empty image.

</details>
