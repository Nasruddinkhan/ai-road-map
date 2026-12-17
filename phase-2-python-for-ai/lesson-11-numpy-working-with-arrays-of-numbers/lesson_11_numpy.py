# Lesson 11: NumPy, working with arrays of numbers
# Run this in Google Colab (paste each section into its own cell)
# or on your computer with:  python lesson_11_numpy.py

# --- 1. Import NumPy and make an array ---
import numpy as np

scores = np.array([72, 85, 90, 64, 88])
print(scores)
print(type(scores))      # <class 'numpy.ndarray'>
print(scores.dtype)      # int64: every item has the same type

# --- 2. Maths on the whole array at once (no loop!) ---
print(scores + 5)        # add 5 to every score
print(scores * 2)
print(scores / 100)      # as fractions

# The same thing with a plain list needs a loop:
plain = [72, 85, 90, 64, 88]
bonus = []
for s in plain:
    bonus.append(s + 5)
print(bonus)

# --- 3. Two arrays: item by item ---
prices = np.array([40, 25, 120, 90])
quantities = np.array([2, 3, 1, 2])
print(prices * quantities)            # [ 80  75 120 180]
print((prices * quantities).sum())    # 455: the total bill

# --- 4. Summary statistics ---
print(scores.sum())      # 399
print(scores.mean())     # 79.8
print(scores.min(), scores.max())
print(scores.std().round(2))     # standard deviation: how spread out (Lesson 17)
print(np.median(scores))
print(scores.argmax())   # position of the biggest value: 2

# --- 5. Indexing and slicing work like lists ---
print(scores[0])         # 72
print(scores[-1])        # 88
print(scores[1:4])       # [85 90 64]

# --- 6. Boolean masks: filter without a loop ---
print(scores >= 80)               # [False  True  True False  True]
print(scores[scores >= 80])       # [85 90 88]
print((scores >= 80).sum())       # 3: True counts as 1

# --- 7. 2D arrays: tables of numbers ---
# rows = students, columns = [hours_studied, hours_slept]
X = np.array([
    [1, 4],
    [2, 8],
    [5, 7],
    [6, 5],
    [8, 8],
    [3, 6],
])
print(X)
print(X.shape)           # (6, 2): 6 rows, 2 columns
print(X[0])              # first row: [1 4]
print(X[:, 0])           # first column (all rows): hours studied
print(X[2, 1])           # row 2, column 1: 7

# --- 8. axis: summarise down columns or across rows ---
print(X.mean(axis=0).round(2))   # average of each column: [4.17 6.33]
print(X.sum(axis=1))     # total hours per student (each row)

# --- 9. Making arrays quickly ---
print(np.arange(0, 10, 2))        # [0 2 4 6 8]  like range()
print(np.linspace(0, 1, 5))       # 5 evenly spaced numbers from 0 to 1
print(np.zeros(3))
print(np.ones((2, 3)))
rng = np.random.default_rng(42)   # random numbers, repeatable with a seed
print(rng.integers(1, 7, size=10))   # 10 dice rolls

# --- 10. Speed: NumPy vs a loop on a million numbers ---
import time

big = np.arange(1_000_000)
big_list = list(range(1_000_000))

t0 = time.time()
total_loop = 0
for n in big_list:
    total_loop += n * 2
loop_time = time.time() - t0

t0 = time.time()
total_np = (big * 2).sum()
np_time = time.time() - t0

print(f"Same answer? {total_loop == total_np}")
print(f"NumPy is roughly {loop_time / np_time:.0f}x faster here")

# --- 11. Mini project: the pass/fail model in one line ---
hours_studied = X[:, 0]
passed = np.array([False, False, True, True, True, False])

predictions = hours_studied >= 4             # predict for every student at once
print(predictions)
accuracy = (predictions == passed).mean() * 100
print(f"Accuracy: {accuracy:.0f}%")

# Try every threshold, still no inner loop over students
for t in range(0, 11):
    acc = ((hours_studied >= t) == passed).mean() * 100
    print(f"  threshold {t:2d}: {acc:5.1f}%")
