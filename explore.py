# Self-Assessment
# 1. A boolean filter checks each row and keeps it if the condition is true.
# 2. df["revenue"] gives me a Series. df[["revenue"]] gives me a
#    one-column DataFrame. The difference matters when a function expects
#    a DataFrame or when I want to keep the table structure.
# 3. With pandas, I can run the same script on an updated sales file
#    without repeating each step by hand in Excel.

from pathlib import Path

import pandas as pd

print("\nExercise 1 — Load the data")
df = pd.read_csv("data/retail_sales.csv")
print(df.head())
print(df.shape)
print(df.columns.tolist())
print(df.dtypes)

print("\nExercise 2 — Filter by region")
south = df[df["region"] == "South"]
print(len(south))
print(south.head())

print("\nExercise 3 — Top five by revenue")
print(df.sort_values("revenue", ascending=False).head(5))

print("\nExercise 4 — South orders with revenue over $1,000")
big_south = df[(df["region"] == "South") & (df["revenue"] > 1000)]
print(len(big_south))
print(big_south.head())

print("\nExercise 5 — Add per-unit price")
df["per_unit"] = df["revenue"] / df["quantity"]
print(df.head())
print(df["per_unit"].mean())

print("\nExercise 6 — Unique regions and counts")
print(df["region"].unique())
print(df["region"].value_counts())

print("\nExercise 7 — Select columns")
selected_columns = df[["region", "product", "revenue"]]
print(selected_columns.shape)

print("\nExercise 8 — Save the results")
output_file = Path("data/explored.csv")
df.to_csv(output_file, index=False)