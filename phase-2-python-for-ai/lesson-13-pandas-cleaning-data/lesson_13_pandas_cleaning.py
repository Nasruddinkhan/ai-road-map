# Lesson 13: Pandas, cleaning data
# Run this in Google Colab (paste each section into its own cell)
# or on your computer with:  python lesson_13_pandas_cleaning.py

# --- 1. Load the messy data ---
import pandas as pd
pd.set_option("display.width", 120)
pd.set_option("display.max_columns", 20)

url = "https://raw.githubusercontent.com/Nasruddinkhan/ai-road-map/main/datasets/cafe_sales_messy.csv"
df = pd.read_csv(url)
print(df)

# --- 2. Diagnose: what's wrong? ---
print(df.shape)
print(df.dtypes)                       # price is text, quantity is float: suspicious!
print(df.isna().sum())                 # missing values per column
print(f"Duplicate rows: {df.duplicated().sum()}")
print(df["city"].value_counts(dropna=False))      # same city, many spellings
print(df["payment"].value_counts(dropna=False))
print(df["quantity"].describe())       # min -2 and max 200: impossible / suspicious

# --- 3. Keep the original, work on a copy ---
clean = df.copy()

# --- 4. Remove duplicate rows ---
clean = clean.drop_duplicates()
print(f"Rows after removing duplicates: {len(clean)}")

# --- 5. Fix messy text: spaces and capital letters ---
clean["city"] = clean["city"].str.strip().str.title()
clean["payment"] = clean["payment"].str.strip().str.upper()
print(clean["city"].value_counts(dropna=False))
print(clean["payment"].value_counts(dropna=False))

# --- 6. Fix numbers stored as text ---
clean["price"] = clean["price"].str.replace("₹", "")
clean["price"] = pd.to_numeric(clean["price"], errors="coerce")   # "unknown" -> NaN
print(clean["price"].unique())
print(clean.dtypes)

# --- 7. Fix dates ---
clean["date"] = pd.to_datetime(clean["date"])
clean["weekday"] = clean["date"].dt.day_name()
print(clean[["date", "weekday"]].head())

# --- 8. Handle impossible values ---
print(clean[(clean["quantity"] <= 0) | (clean["quantity"] > 50)])
clean = clean[~(clean["quantity"] <= 0)].copy()       # negative quantity: a typo, drop it
clean.loc[clean["quantity"] > 50, "quantity"] = None  # 200 chais? mark as unknown instead
print(clean["quantity"].describe())

# --- 9. Handle missing values ---
print(clean.isna().sum())

# Price: every item always has the same price, so fill it from the item
item_price = clean.groupby("item")["price"].median()
print(item_price)
clean["price"] = clean["price"].fillna(clean["item"].map(item_price))

# Quantity: fill with the median (the typical order)
median_qty = clean["quantity"].median()
clean["quantity"] = clean["quantity"].fillna(median_qty)

# City and payment: we can't guess them, so label them clearly
clean["city"] = clean["city"].fillna("Unknown")
clean["payment"] = clean["payment"].fillna("UNKNOWN")

print(clean.isna().sum())

# --- 10. Final types and a new column ---
clean["quantity"] = clean["quantity"].astype(int)
clean["price"] = clean["price"].astype(int)
clean["total"] = clean["quantity"] * clean["price"]
clean = clean.reset_index(drop=True)
print(clean)
print(clean.dtypes)

# --- 11. Before vs after ---
print(f"Rows: {len(df)} -> {len(clean)}")
print(f"Missing values: {df.isna().sum().sum()} -> {clean.isna().sum().sum()}")
print(f"City spellings: {df['city'].nunique()} -> {clean['city'].nunique()}")

# --- 12. Now the data can answer questions ---
print(clean.groupby("city")["total"].sum().sort_values(ascending=False))
print(clean.groupby("item")["quantity"].sum().sort_values(ascending=False))
print(clean["payment"].value_counts())

# --- 13. Save the clean data ---
clean.to_csv("cafe_sales_clean.csv", index=False)
print("Saved cafe_sales_clean.csv")
