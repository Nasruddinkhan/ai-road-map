# Lesson 15/48 · Phase 2: Mini-Project: Explore a Real Dataset 🐧

> **Why this matters:** This is your Phase 2 graduation project. You'll take a **real** scientific dataset and do what data scientists do first on every AI project: load it, check it, clean it, ask questions, chart the answers, and write down the findings. Everything from Lessons 6 to 14 comes together here.

### ▶️ Run this lesson's code

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Nasruddinkhan/ai-road-map/blob/main/phase-2-python-for-ai/lesson-15-mini-project-explore-a-real-dataset/lesson_15_penguins_project.ipynb)

| Way | How |
|---|---|
| **Google Colab** (easiest) | Click **Open in Colab** above, then **Runtime → Run all**. Edit any cell and run it again. **File → Save a copy in Drive** keeps your changes. |
| **View on GitHub** | Open [`lesson_15_penguins_project.ipynb`](lesson_15_penguins_project.ipynb) to see the code, tables **and charts**. |
| **GitHub Actions** | Repo **Actions** tab → **Run lesson code** → **Run workflow**, type `15`. |
| **Plain Python file** | [`lesson_15_penguins_project.py`](lesson_15_penguins_project.py) |

📊 **Dataset:** [`datasets/penguins.csv`](../../datasets/penguins.csv), the **Palmer Penguins** dataset: 344 real penguins measured by Dr. Kristen Gorman at Palmer Station, Antarctica (public domain, CC0).

| Column | Meaning |
|---|---|
| `species` | Adelie, Chinstrap or Gentoo |
| `island` | Biscoe, Dream or Torgersen |
| `bill_length_mm`, `bill_depth_mm` | Size of the beak |
| `flipper_length_mm` | Length of the wing-like flipper |
| `body_mass_g` | Weight in grams |
| `sex` | male / female |
| `year` | 2007, 2008 or 2009 |

## The project workflow

```
 1. LOAD   →  2. LOOK   →  3. CLEAN   →  4. ASK & ANSWER   →  5. CONCLUDE
 read_csv     head, info    dropna,       groupby, crosstab,     write down
              describe      fillna        charts                 findings
 (Lesson 12)  (Lesson 12)   (Lesson 13)   (Lessons 12 + 14)      (you!)
```

This is called **exploratory data analysis (EDA)**. It always comes **before** building a model.

## 1–2. Load and look

```python
df = pd.read_csv(url)
df.shape                    # (344, 8)
df.info()                   # some columns have fewer than 344 values → missing data!
df["species"].value_counts()
```

```
Adelie       152
Gentoo       124
Chinstrap     68
```

## 3. Clean

```python
df.isna().sum()     # bill/flipper/mass: 2 missing each, sex: 11 missing
```

Looking at the missing rows shows **2 penguins with no measurements at all**: useless, so drop them. 9 more have only `sex` missing; the measurements are fine, so keep them and label sex `"unknown"`.

```python
penguins = df.dropna(subset=["bill_length_mm"]).copy()
penguins["sex"] = penguins["sex"].fillna("unknown")
penguins["body_mass_kg"] = penguins["body_mass_g"] / 1000   # easier to read
```

## 4. Ask and answer

Good EDA is driven by **questions**. Here are six, each answered with one tool from Phase 2.

### Q1. Which species is the heaviest? → `groupby` + bar chart

```
           bill_length_mm  bill_depth_mm  flipper_length_mm  body_mass_g
Adelie               38.8           18.3              190.0       3700.7
Chinstrap            48.8           18.4              195.8       3733.1
Gentoo               47.5           15.0              217.2       5076.0
```

**Gentoo**, by far: about 1.4 kg heavier than the others, with much longer flippers.

### Q2. Who lives where? → `pd.crosstab`

```
species    Adelie  Chinstrap  Gentoo
island
Biscoe         44          0     123
Dream          56         68       0
Torgersen      51          0       0
```

`crosstab` counts every combination of two categories. Gentoo live **only** on Biscoe, Chinstrap **only** on Dream; Adelie are everywhere.

### Q3. How are weights spread out? → overlapping histograms

Adelie and Chinstrap overlap almost completely; Gentoo form their own heavier group.

### Q4. Do bigger flippers mean a heavier penguin? → scatter + correlation

Yes: correlation **0.87**, a strong positive relationship. The scatter shows Gentoo in the top-right corner.

### Q5. Can bill shape tell the species apart? → coloured scatter

![Bill length vs bill depth, coloured by species](images/bill_length_vs_depth.png)

**Three clear groups!** Adelie have short, deep bills; Gentoo long, shallow bills; Chinstrap long, deep bills. Neither measurement alone separates all three, but **together** they do. That's why ML models use several features at once.

### Q6. Are males bigger? → `groupby` on two columns

```
sex        female  male
Adelie       3.37  4.04
Chinstrap    3.53  3.94
Gentoo       4.68  5.48
```

Yes, in every species. (`.unstack()` turned the second group, `sex`, into columns, so the table is easier to read.)

## 5. Bonus: your first hand-made classifier 🎯

The charts suggest simple rules. Let's turn them into a function (Lesson 9) and test it on all 342 penguins:

```python
def predict_species(row):
    if row["flipper_length_mm"] >= 206:
        return "Gentoo"           # long flippers: only Gentoo
    elif row["bill_length_mm"] >= 43:
        return "Chinstrap"        # short flippers + long bill
    else:
        return "Adelie"           # short flippers + short bill

penguins["predicted"] = penguins.apply(predict_species, axis=1)   # run it on every row
accuracy = (penguins["predicted"] == penguins["species"]).mean() * 100
```

```
Hand-made rule accuracy: 94.2%

predicted  Adelie  Chinstrap  Gentoo
species
Adelie        142          7       2
Chinstrap       4         58       6
Gentoo          0          1     122
```

That last table is a **confusion matrix**: rows are the real species, columns are what we predicted. The diagonal (142, 58, 122) is correct; everything else is a mistake. You'll use these constantly in Phase 4 (Lesson 24).

**94% from three lines that a human wrote by looking at charts.** In Phase 4 the computer will find rules like these by itself (a decision tree, Lesson 25), and you'll test them fairly on data they haven't seen (Lesson 23).

## Findings

The notebook prints these at the end:

1. 342 penguins, 3 species, 3 islands; 2 rows dropped (no measurements).
2. Gentoo are the heaviest: 5.08 kg on average.
3. Gentoo live only on Biscoe; Chinstrap only on Dream; Adelie on all three.
4. Longer flippers go with heavier bodies (correlation 0.87).
5. Bill length + bill depth separate the three species into clear groups.
6. Males are heavier than females in every species.
7. A 3-line hand-made rule identifies the species 94% of the time.

**Writing findings down is part of the job.** A chart nobody explains doesn't help anyone decide anything.

## What you used from Phase 2

| Lesson | Used here for |
|---|---|
| 6 Variables, f-strings | Printing results |
| 7 Lists and dictionaries | The `colours` dictionary for charts |
| 8 If-statements and loops | The species rule; looping over species to draw each colour |
| 9 Functions | `predict_species()` |
| 10 Libraries and files | `import`, loading a CSV from a URL |
| 11 NumPy | Masks, `.mean()` for accuracy |
| 12 Pandas exploring | `info`, `describe`, `groupby`, `value_counts`, `crosstab` |
| 13 Pandas cleaning | `isna`, `dropna`, `fillna` |
| 14 Matplotlib | Bar, histogram and scatter charts |

## Your project (60–90 min)

**Part A, extend the penguin analysis.** Answer at least 3 of these in the notebook, each with code + a chart or table + one sentence:

1. Did penguins get heavier or lighter between 2007 and 2009? (`groupby("year")`)
2. On Dream island, how do Adelie and Chinstrap compare in flipper length?
3. Which measurement varies the most **within** a species? (`groupby("species").std()`)
4. Can you beat 94.2%? Change the thresholds or use different features in `predict_species`.
5. Your own question!

**Part B, your own dataset (optional but recommended).** Pick a small CSV that interests you and repeat the 5-step workflow. Some free, beginner-friendly options:

- [Kaggle Datasets](https://www.kaggle.com/datasets) (search "beginner"): e.g. Titanic, Netflix titles, World Happiness, IPL matches
- [data.gov.in](https://data.gov.in): Indian government open data
- [Our World in Data](https://ourworldindata.org): CO₂, population, health, with CSV downloads

Save your notebook into this lesson folder (Colab: **File → Save a copy in GitHub**). It's your first **portfolio project** (Lesson 47).

### My findings

| # | Question | Tool / chart used | Finding |
|---|---|---|---|
| 1 | | | |
| 2 | | | |
| 3 | | | |
| Bonus | My best `predict_species` accuracy | | |

## Go deeper (free)

**Kaggle Learn: "Pandas"** and **"Data Visualization"** mini-courses: short, hands-on, and they give you a certificate.
👉 https://www.kaggle.com/learn/pandas · https://www.kaggle.com/learn/data-visualization

## Quick check

1. What are the 5 steps of the EDA workflow?
2. Why drop the 2 penguins with no measurements but keep the 9 with missing `sex`?
3. What does `pd.crosstab(a, b)` count?
4. Why do bill length **and** bill depth together separate the species better than either alone?
5. In the confusion matrix, where are the correct predictions?
6. Our rule was written by looking at all 342 penguins and then tested on the same 342. Why might 94.2% be a little too optimistic?

## Next time

🎉 **Phase 2 complete!** Next is **Phase 3: Just-enough Math**, starting with **Lesson 16: Vectors and matrices** (spoiler: you've already been using them, they're NumPy arrays).

---

<details>
<summary><b>Answers</b> (click to reveal)</summary>

1. Load → look → clean → ask and answer (with tables and charts) → conclude (write findings).
2. The 2 have no useful information at all; the 9 still have all their measurements, so dropping them would waste good data.
3. How many rows have each combination of the two categories (e.g. each species on each island).
4. Each measurement alone has overlapping groups (e.g. Chinstrap and Gentoo both have long bills), but in two dimensions the groups sit in different places on the chart.
5. On the diagonal (top-left to bottom-right).
6. We chose the thresholds by looking at the same data we tested on. A fair test uses penguins the rule has never seen (a train/test split, Lesson 23).

</details>
