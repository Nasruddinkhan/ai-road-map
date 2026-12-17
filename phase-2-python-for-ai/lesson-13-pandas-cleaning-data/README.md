# Lesson 13/48 · Phase 2: Pandas: Cleaning Data

> **Why this matters:** Real data is messy: typos, missing values, duplicates, numbers stored as text, the same city spelled five ways. Remember **"garbage in, garbage out"** from Lesson 2: a model trained on messy data learns messy patterns. Data scientists often say **most of their time goes on cleaning**. This lesson teaches the core moves.

### ▶️ Run this lesson's code

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Nasruddinkhan/ai-road-map/blob/main/phase-2-python-for-ai/lesson-13-pandas-cleaning-data/lesson_13_pandas_cleaning.ipynb)

| Way | How |
|---|---|
| **Google Colab** (easiest) | Click **Open in Colab** above, then **Runtime → Run all**. Edit any cell and run it again. **File → Save a copy in Drive** keeps your changes. |
| **View on GitHub** | Open [`lesson_13_pandas_cleaning.ipynb`](lesson_13_pandas_cleaning.ipynb) to see the code and its output. |
| **GitHub Actions** | Repo **Actions** tab → **Run lesson code** → **Run workflow**, type `13`. |
| **Plain Python file** | [`lesson_13_pandas_cleaning.py`](lesson_13_pandas_cleaning.py) |

📊 **Dataset:** [`datasets/cafe_sales_messy.csv`](../../datasets/cafe_sales_messy.csv), 25 café orders with **deliberate** problems.

## The core idea: diagnose, then fix

```
 1. LOOK       2. DIAGNOSE          3. FIX               4. CHECK
 head()   ──►  isna().sum()    ──►  drop / fill /   ──►  same checks
 dtypes        duplicated()         convert / tidy      again → 0 problems
               value_counts()
               describe()
```

| Problem | How to spot it | How to fix it |
|---|---|---|
| **Duplicate rows** | `df.duplicated().sum()` | `df.drop_duplicates()` |
| **Messy text** (`" Mumbai "`, `"delhi"`) | `df["city"].value_counts()` | `.str.strip().str.title()` |
| **Numbers stored as text** (`"₹40"`) | `df.dtypes` shows text, not a number | `.str.replace("₹", "")` + `pd.to_numeric(...)` |
| **Dates stored as text** | `df.dtypes` | `pd.to_datetime(...)` |
| **Impossible values** (−2 sandwiches) | `df.describe()` min/max | Drop the row, or mark as missing |
| **Missing values** (`NaN`) | `df.isna().sum()` | Drop, or **fill** (`fillna`) with a sensible value |

`NaN` ("Not a Number") is how Pandas shows a **missing** value.

### Everyday analogy: washing vegetables 🥕

You don't cook vegetables straight from the market bag. You remove the rotten ones (impossible values), throw out the duplicates you bought by mistake, cut them into the same size (consistent formats), and only then cook (train a model).

## 1. Diagnose

```python
df = pd.read_csv(url)
df.dtypes             # price is text (₹40), quantity is float: suspicious
df.isna().sum()       # city 1, quantity 1, payment 1 missing
df.duplicated().sum() # 2 duplicate rows
df["city"].value_counts(dropna=False)
```

```
Mumbai      6
Pune        5
Delhi       4
Jaipur      4
delhi       1      ← lowercase
 Mumbai     1      ← extra spaces
DELHI       1      ← uppercase
NaN         1      ← missing
pune        1
Delhi       1      ← trailing space
```

**Four cities, nine spellings.** Group by city now and you'd get nonsense.

`df["quantity"].describe()` shows a **min of −2** and a **max of 200**: one is impossible, the other is very suspicious for a café.

## 2. Always work on a copy

```python
clean = df.copy()
```

Keep the original untouched so you can compare, or start again if a step goes wrong.

## 3. Duplicates

```python
clean = clean.drop_duplicates()    # 25 → 23 rows
```

## 4. Messy text

```python
clean["city"] = clean["city"].str.strip().str.title()      # " mumbai " → "Mumbai"
clean["payment"] = clean["payment"].str.strip().str.upper() # "upi" → "UPI"
```

`.str` lets you use text methods (`strip`, `title`, `upper`, `lower`, `replace`, …) on a **whole column** at once.

## 5. Numbers and dates stored as text

```python
clean["price"] = clean["price"].str.replace("₹", "")
clean["price"] = pd.to_numeric(clean["price"], errors="coerce")
```

`errors="coerce"` means "if something can't be turned into a number (like `"unknown"`), make it `NaN` instead of crashing". Notice that `"unknown"` was a **hidden** missing value: `isna()` didn't count it until we converted the column.

```python
clean["date"] = pd.to_datetime(clean["date"])
clean["weekday"] = clean["date"].dt.day_name()   # bonus: a new feature for free
```

## 6. Impossible and suspicious values

```python
clean = clean[~(clean["quantity"] <= 0)].copy()        # −2 sandwiches: impossible → drop
clean.loc[clean["quantity"] > 50, "quantity"] = None   # 200 chais: probably a typo → unknown
```

`~` means "NOT": keep the rows where quantity is *not* ≤ 0.

**Drop or keep?** There's no single rule. Ask: is it *impossible* (drop or fix it), or just *unusual* (it might be real, e.g. a big office order)? When unsure, mark it missing or ask whoever owns the data.

## 7. Missing values: drop or fill?

| Option | Code | Use when |
|---|---|---|
| **Drop** the rows | `df.dropna()` | Only a few rows are affected, and you have plenty of data |
| **Fill** with a typical value | `df["qty"].fillna(df["qty"].median())` | Numbers; median is safer than mean when there are outliers |
| **Fill** from other columns | price from the item's usual price | You can work out the real value |
| **Fill** with a label | `df["city"].fillna("Unknown")` | Text categories you can't guess |

```python
item_price = clean.groupby("item")["price"].median()
clean["price"] = clean["price"].fillna(clean["item"].map(item_price))   # Sandwich → 90

clean["quantity"] = clean["quantity"].fillna(clean["quantity"].median())
clean["city"] = clean["city"].fillna("Unknown")
clean["payment"] = clean["payment"].fillna("UNKNOWN")
```

⚠️ Filling **invents** data. Fill thoughtfully, and note what you did.

## 8. Check again

```
Rows: 25 -> 22
Missing values: 3 -> 0
City spellings: 9 -> 5
```

Now `groupby` gives real answers:

```
city              item          quantity
Delhi      830    Samosa        24
Mumbai     730    Masala Chai   15
Pune       720    Cold Coffee    7
Jaipur     210    Sandwich       6
Unknown     90
```

Finally, save it: `clean.to_csv("cafe_sales_clean.csv", index=False)`.

## Why this matters for AI 🎯

What would happen if we skipped cleaning and trained a model on the raw data?

- **"Delhi", "delhi" and "DELHI"** would look like three different cities.
- The **duplicate rows** would count twice, so the model over-learns those orders.
- **200 chais** would drag the average quantity from about 2 to over 10.
- **"₹40"** isn't a number at all, so the model couldn't use price.

Clean data is the foundation for everything in Phases 4 to 6.

## Try it yourself (30 min)

Open the notebook in Colab (button above) and add your own cells:

1. **Diagnose:** load the messy file again and write down every problem you can find **before** looking at the fixes.
2. **Revenue:** using `clean`, which **weekday** had the highest total revenue?
3. **Different choice:** instead of marking 200 chais as unknown, **drop** that row. How does the total for Mumbai change?
4. **Mean vs median:** on the raw data, compare `df["quantity"].mean()` and `.median()`. Which is affected more by the 200? Why is median safer for filling?
5. **Make your own mess:** create a small DataFrame with 5 rows of student names and marks, with at least one duplicate, one missing mark and one name with extra spaces. Clean it.

   ```python
   messy = pd.DataFrame({
       "name": ["Ali", " sara", "Ravi", "Ali", "Meena"],
       "marks": [78, 85, None, 78, 91],
   })
   ```

### My answers

| Task | My code | Answer |
|---|---|---|
| Problems I found | | |
| Best weekday | | |
| Mumbai total after dropping | | |
| Mean vs median | | |
| My own messy data, cleaned | | |

## Go deeper (free)

**Kaggle Learn: "Data Cleaning"**, a free hands-on mini-course with notebooks.
👉 https://www.kaggle.com/learn/data-cleaning

## Quick check

1. What does `NaN` mean?
2. Which command counts missing values in each column?
3. What does `errors="coerce"` do in `pd.to_numeric`?
4. Why is the median often better than the mean for filling missing numbers?
5. Why work on `df.copy()` instead of the original?
6. Name two problems that messy data could cause for a machine-learning model.

## Next time

**Lesson 14: Charts with Matplotlib** (seeing patterns at a glance instead of reading tables).

---

<details>
<summary><b>Answers</b> (click to reveal)</summary>

1. "Not a Number": a missing value.
2. `df.isna().sum()`.
3. Turns values that can't be converted (like `"unknown"`) into `NaN` instead of raising an error.
4. The median isn't pulled up or down by extreme values (outliers), so it's closer to a "typical" value.
5. So you can compare before and after, and start again if a step goes wrong.
6. Any two: the same category spelled differently is treated as different categories; duplicates get counted twice; outliers distort averages and patterns; numbers stored as text can't be used; missing values can crash training.

</details>
