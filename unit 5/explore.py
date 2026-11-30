from pathlib import Path

import pandas as pd

DATA_DIR = Path(__file__).resolve().parent / "data"
SALES_FILE = DATA_DIR / "retail_sales.csv"
EXPLORED_FILE = DATA_DIR / "explored.csv"

df = pd.read_csv(SALES_FILE)

print("--- Excerise 1: Load it ---")

print(df.head())
print(df.shape)
print(df.columns.tolist())
print(df.dtypes)

print("--- Excerise 2: Filter by region ---")

south = df[df["region"] == "South"]
print(len(south))
print(south.head())

print("--- Excerise 3: Top 5 by revenue ---")

top_five = df.sort_values("revenue", ascending=False).head(5)
print(top_five)

print("--- Excerise 4: Two-condition filter ---")

big_south = df[(df["region"] == "South") & (df["revenue"] > 100)]
print(len(big_south))
print(big_south.head())

print("--- Excerise 5: A new column ---")

df["per_unit"] = df["revenue"] / df["quantity"]
print(df.head())
print(df["per_unit"].mean())

print("--- Exercise 6: Unique values ---")

print(df["region"].unique())
print(df["region"].value_counts())

print("--- Exercise 7: Select columns ---")

selected = df[["region", "product", "revenue"]]
print(selected.shape)

print(selected.shape)

print("--- Excerise 8: Save ---")

df.to_csv(EXPLORED_FILE, index=False)
print(f"Saved {EXPLORED_FILE}: {EXPLORED_FILE.exists()}")


# Self Assessment 

#1 - A boolean filter allows you to select specific rows of data based on whether they meet a certain condition. 
# If the condition is true the row is included but if it is false the row is excluded.

#2 df["revenue"] returns a single column as a Series but df[["revenue"]] returns the column as a DataFrame.
# The distinction matters when you are performing actions that require a table structure rather than just a bunch if values

#3 - I would choose Pandas because it allows me to automate repetitive tasks like filtering and calculating data.