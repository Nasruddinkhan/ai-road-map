# Lesson 12: Pandas, loading and exploring tables of data
# Run this in Google Colab (paste each section into its own cell)
# or on your computer with:  python lesson_12_pandas_exploring.py

# --- 1. Load a CSV file straight from the internet ---
import pandas as pd
pd.set_option("display.width", 120)        # show wide tables without "..."
pd.set_option("display.max_columns", 20)

url = "https://raw.githubusercontent.com/Nasruddinkhan/ai-road-map/main/datasets/students.csv"
df = pd.read_csv(url)        # df = "DataFrame", the usual name for a table
print(df.head())             # first 5 rows

# --- 2. First look: size, columns, types ---
print(df.shape)              # (rows, columns)
print(df.columns.tolist())
print(df.dtypes)             # numbers were converted for you (unlike Lesson 10!)

# --- 3. More ways to peek ---
print(df.tail(3))            # last 3 rows
print(df.sample(3, random_state=1))   # 3 random rows
df.info()                    # columns, types, and how many values are filled in

# --- 4. Summary statistics for every number column ---
print(df.describe().round(1))

# --- 5. Select one column (a Series) ---
scores = df["final_score"]
print(type(scores))          # pandas Series: one column
print(scores.head())
print(f"Mean: {scores.mean():.1f}, max: {scores.max()}, min: {scores.min()}")

# --- 6. Select several columns (a smaller DataFrame) ---
print(df[["student_id", "hours_studied", "final_score"]].head())

# --- 7. Filter rows with a condition (a boolean mask, like NumPy) ---
top = df[df["final_score"] >= 70]
print(top)
print(f"{len(top)} students scored 70 or more")

# Two conditions: use & (and), | (or), with brackets around each
delhi_hard_workers = df[(df["city"] == "Delhi") & (df["hours_studied"] >= 7)]
print(delhi_hard_workers)

# --- 8. Sort ---
print(df.sort_values("final_score", ascending=False).head(5))

# --- 9. Count categories ---
print(df["city"].value_counts())
print(df["passed"].value_counts())

# --- 10. Group and compare ---
print(df.groupby("city")["final_score"].mean().round(1).sort_values(ascending=False))
print(df.groupby("passed")[["hours_studied", "hours_slept", "attendance_pct"]].mean().round(1))

# --- 11. Add a new column ---
df["total_hours"] = df["hours_studied"] + df["hours_slept"]
df["grade"] = pd.cut(df["final_score"], bins=[0, 49, 64, 79, 100],
                     labels=["Fail", "C", "B", "A"])
print(df[["student_id", "final_score", "grade", "total_hours"]].head(8))
print(df["grade"].value_counts().sort_index())

# --- 12. Pick rows and columns with .loc ---
print(df.loc[0])                                  # one row by its label
print(df.loc[df["grade"] == "A", ["student_id", "city", "final_score"]])

# --- 13. Mini project: which feature best predicts passing? ---
def best_rule(data, feature):
    best_t, best_acc = None, 0
    for t in sorted(data[feature].unique()):
        acc = ((data[feature] >= t) == data["passed"]).mean() * 100
        if acc > best_acc:
            best_t, best_acc = t, acc
    return best_t, best_acc

for feature in ["hours_studied", "hours_slept", "attendance_pct", "previous_score"]:
    t, acc = best_rule(df, feature)
    print(f"{feature:15s} >= {t:3d}  ->  {acc:.1f}% accurate")

print(df[["hours_studied", "hours_slept", "attendance_pct", "previous_score", "final_score"]]
      .corr()["final_score"].round(2).sort_values(ascending=False))
