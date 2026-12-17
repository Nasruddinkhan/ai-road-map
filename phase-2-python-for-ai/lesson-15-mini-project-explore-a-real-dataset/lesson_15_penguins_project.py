# Lesson 15: Mini-project, explore a real dataset (Palmer Penguins)
# Run this in Google Colab (paste each section into its own cell)
# or on your computer with:  python lesson_15_penguins_project.py

# --- 1. Setup: import libraries and load the data ---
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
pd.set_option("display.width", 120)
pd.set_option("display.max_columns", 20)

url = "https://raw.githubusercontent.com/Nasruddinkhan/ai-road-map/main/datasets/penguins.csv"
df = pd.read_csv(url)
print(df.head())

# --- 2. First look (the Lesson 12 checklist) ---
print(df.shape)
df.info()
print(df.describe().round(1))
print(df["species"].value_counts())
print(df["island"].value_counts())

# --- 3. Find the problems (Lesson 13) ---
print(df.isna().sum())
print(f"Duplicate rows: {df.duplicated().sum()}")
print(df[df["bill_length_mm"].isna()])     # rows with no measurements at all

# --- 4. Clean ---
penguins = df.dropna(subset=["bill_length_mm"]).copy()   # 2 penguins with no measurements
penguins["sex"] = penguins["sex"].fillna("unknown")      # sex wasn't recorded for a few
penguins["body_mass_kg"] = penguins["body_mass_g"] / 1000
print(f"Rows: {len(df)} -> {len(penguins)}")
print(penguins.isna().sum().sum(), "missing values left")

# --- 5. Question 1: which species is the heaviest? ---
by_species = penguins.groupby("species")[
    ["bill_length_mm", "bill_depth_mm", "flipper_length_mm", "body_mass_g"]].mean().round(1)
print(by_species)

body_mass_avg = penguins.groupby("species")["body_mass_kg"].mean().sort_values()
plt.figure(figsize=(7, 4))
plt.barh(body_mass_avg.index, body_mass_avg.values, color=["tab:orange", "tab:purple", "tab:cyan"])
plt.title("Average body mass by species")
plt.xlabel("Body mass (kg)")
plt.show()

# --- 6. Question 2: which species live on which island? ---
print(pd.crosstab(penguins["island"], penguins["species"]))

# --- 7. Question 3: how are body masses spread out, per species? ---
colours = {"Adelie": "tab:orange", "Chinstrap": "tab:purple", "Gentoo": "tab:cyan"}

plt.figure(figsize=(8, 4))
for species, colour in colours.items():
    subset = penguins[penguins["species"] == species]
    plt.hist(subset["body_mass_kg"], bins=15, alpha=0.6, color=colour, label=species)
plt.title("Body mass distribution by species")
plt.xlabel("Body mass (kg)")
plt.ylabel("Number of penguins")
plt.legend()
plt.show()

# --- 8. Question 4: bigger flippers, heavier penguin? ---
plt.figure(figsize=(8, 5))
for species, colour in colours.items():
    subset = penguins[penguins["species"] == species]
    plt.scatter(subset["flipper_length_mm"], subset["body_mass_kg"],
                color=colour, label=species, alpha=0.7)
plt.title("Flipper length vs body mass")
plt.xlabel("Flipper length (mm)")
plt.ylabel("Body mass (kg)")
plt.legend()
plt.grid(alpha=0.3)
plt.show()

print(penguins[["flipper_length_mm", "body_mass_g", "bill_length_mm", "bill_depth_mm"]].corr().round(2))

# --- 9. Question 5: can bill shape tell the species apart? ---
plt.figure(figsize=(8, 5))
for species, colour in colours.items():
    subset = penguins[penguins["species"] == species]
    plt.scatter(subset["bill_length_mm"], subset["bill_depth_mm"],
                color=colour, label=species, alpha=0.7)
plt.title("Bill length vs bill depth: three clear groups")
plt.xlabel("Bill length (mm)")
plt.ylabel("Bill depth (mm)")
plt.legend()
plt.grid(alpha=0.3)
plt.show()

# --- 10. Question 6: are males bigger than females? ---
known_sex = penguins[penguins["sex"] != "unknown"]
print(known_sex.groupby(["species", "sex"])["body_mass_kg"].mean().round(2).unstack())

# --- 11. Bonus: a hand-made species classifier ---
def predict_species(row):
    """A rule written from the charts above, not learned by a computer (yet!)."""
    if row["flipper_length_mm"] >= 206:
        return "Gentoo"           # long flippers: only Gentoo
    elif row["bill_length_mm"] >= 43:
        return "Chinstrap"        # short flippers + long bill
    else:
        return "Adelie"           # short flippers + short bill

penguins["predicted"] = penguins.apply(predict_species, axis=1)
accuracy = (penguins["predicted"] == penguins["species"]).mean() * 100
print(f"Hand-made rule accuracy: {accuracy:.1f}%")

# Where does it go wrong? Rows = real species, columns = predicted
print(pd.crosstab(penguins["species"], penguins["predicted"]))

# --- 12. Summary of findings ---
heaviest = body_mass_avg.idxmax()
print("FINDINGS")
print(f"1. {len(penguins)} penguins, 3 species, 3 islands, 2 rows dropped (no measurements).")
print(f"2. {heaviest} are the heaviest: {body_mass_avg.max():.2f} kg on average.")
print("3. Gentoo live only on Biscoe; Chinstrap only on Dream; Adelie on all three.")
print("4. Longer flippers go with heavier bodies (correlation 0.87).")
print("5. Bill length + bill depth separate the three species into clear groups.")
print("6. Males are heavier than females in every species.")
print(f"7. A 3-line hand-made rule identifies the species {accuracy:.0f}% of the time.")
