# Datasets

Small datasets used by the lessons. Load any of them from code (Colab, GitHub Actions or your computer) with its raw GitHub URL:

```python
import pandas as pd
df = pd.read_csv("https://raw.githubusercontent.com/Nasruddinkhan/ai-road-map/main/datasets/students.csv")
```

| File | Rows | Used in | What it is | Source |
|---|---|---|---|---|
| [`students.csv`](students.csv) | 40 | Lessons 10, 12, 14 | Study hours, sleep, attendance and exam scores for 40 made-up students; `passed` is `final_score >= 50` | Generated for this course (synthetic, not real people) |
| [`cafe_sales_messy.csv`](cafe_sales_messy.csv) | 25 | Lesson 13 | A café's orders with deliberate problems: duplicates, missing values, `₹` prices stored as text, inconsistent city names, impossible quantities | Made up for this course |
| [`penguins.csv`](penguins.csv) | 344 | Lesson 15 | Measurements of three penguin species in Antarctica | [Palmer Penguins](https://allisonhorst.github.io/palmerpenguins/) by Allison Horst, Alison Hill and Kristen Gorman (data from Palmer Station LTER), CC0 public domain |
