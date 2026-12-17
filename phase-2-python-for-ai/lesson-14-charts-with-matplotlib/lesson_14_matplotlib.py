# Lesson 14: Charts with Matplotlib
# Run this in Google Colab (paste each section into its own cell)
# or on your computer with:  python lesson_14_matplotlib.py

# --- 1. Import and load the data ---
import matplotlib.pyplot as plt
import pandas as pd

url = "https://raw.githubusercontent.com/Nasruddinkhan/ai-road-map/main/datasets/students.csv"
df = pd.read_csv(url)
print(df.shape)

# --- 2. Your first chart: a line chart ---
months = [1, 2, 3, 4, 5, 6, 7]
savings = [1500, 3000, 4500, 6000, 7500, 9000, 10500]

plt.plot(months, savings)
plt.title("My savings")
plt.xlabel("Month")
plt.ylabel("Savings (₹)")
plt.show()

# --- 3. Make it nicer: markers, colour, grid ---
plt.figure(figsize=(7, 4))
plt.plot(months, savings, marker="o", color="tab:green", label="Saving ₹1,500/month")
plt.axhline(10000, color="tab:red", linestyle="--", label="Goal: ₹10,000")
plt.title("Savings goal reached in month 7")
plt.xlabel("Month")
plt.ylabel("Savings (₹)")
plt.grid(alpha=0.3)
plt.legend()
plt.show()

# --- 4. Bar chart: compare categories ---
city_counts = df["city"].value_counts()
print(city_counts)

plt.figure(figsize=(7, 4))
plt.bar(city_counts.index, city_counts.values, color="tab:blue")
plt.title("Students per city")
plt.ylabel("Number of students")
plt.show()

# --- 5. Histogram: how values are spread out ---
plt.figure(figsize=(7, 4))
plt.hist(df["final_score"], bins=10, color="tab:purple", edgecolor="white")
plt.axvline(50, color="tab:red", linestyle="--", label="Pass mark (50)")
plt.title("Distribution of final scores")
plt.xlabel("Final score")
plt.ylabel("Number of students")
plt.legend()
plt.show()

# --- 6. Scatter plot: the relationship between two numbers ---
plt.figure(figsize=(7, 4))
plt.scatter(df["hours_studied"], df["final_score"], color="tab:orange")
plt.title("More study, higher scores")
plt.xlabel("Hours studied")
plt.ylabel("Final score")
plt.grid(alpha=0.3)
plt.show()

# --- 7. Scatter coloured by the label: see the pattern ---
passed = df[df["passed"]]
failed = df[~df["passed"]]

plt.figure(figsize=(7, 4))
plt.scatter(passed["hours_studied"], passed["hours_slept"], color="tab:green", label="Passed", s=60)
plt.scatter(failed["hours_studied"], failed["hours_slept"], color="tab:red", label="Failed", s=60, marker="x")
plt.axvline(4.5, color="gray", linestyle="--", label="Rule: studied ≥ 5h")
plt.title("Each dot is a student")
plt.xlabel("Hours studied")
plt.ylabel("Hours slept")
plt.legend()
plt.show()

# --- 8. Several charts side by side: subplots ---
fig, axes = plt.subplots(1, 3, figsize=(13, 4))

axes[0].hist(df["hours_studied"], bins=6, color="tab:blue", edgecolor="white")
axes[0].set_title("Hours studied")

axes[1].hist(df["hours_slept"], bins=6, color="tab:cyan", edgecolor="white")
axes[1].set_title("Hours slept")

avg_by_pass = df.groupby("passed")["hours_studied"].mean()
axes[2].bar(["Failed", "Passed"], avg_by_pass.values, color=["tab:red", "tab:green"])
axes[2].set_title("Average hours studied")

plt.tight_layout()
plt.show()

# --- 9. Quick charts straight from Pandas ---
df.groupby("city")["final_score"].mean().sort_values().plot(
    kind="barh", figsize=(7, 4), color="tab:olive", title="Average final score by city")
plt.xlabel("Average final score")
plt.show()

# --- 10. Save a chart as an image file ---
plt.figure(figsize=(7, 4))
plt.scatter(df["hours_studied"], df["final_score"])
plt.title("Hours studied vs final score")
plt.xlabel("Hours studied")
plt.ylabel("Final score")
plt.savefig("study_vs_score.png", dpi=150, bbox_inches="tight")
plt.show()
print("Saved study_vs_score.png")
