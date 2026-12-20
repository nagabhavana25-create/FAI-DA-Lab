import pandas as pd
import numpy as np

df = pd.read_csv("students.csv")

print("Original Dataset:")
print(df)

print("\nDataset Information:")
print(df.info())

print("\nMissing Values:")
print(df.isnull().sum())

df = df.drop_duplicates()

df["Age"] = pd.to_numeric(df["Age"], errors="coerce")
df["Marks"] = pd.to_numeric(df["Marks"], errors="coerce")

df["Age"] = df["Age"].fillna(df["Age"].mean())
df["Marks"] = df["Marks"].fillna(df["Marks"].mean())

df["Age"] = df["Age"].astype(int)

print("\nCleaned Dataset:")
print(df)

print("\nFiltered Students (Marks above 80):")
print(df[df["Marks"] > 80])

print("\nSorted Dataset:")
print(df.sort_values(by="Marks", ascending=False))

print("\nDepartment-wise Average Marks:")
print(df.groupby("Department")["Marks"].mean())

marks = df["Marks"].to_numpy()

print("\nNumPy Vectorized Total:", np.sum(marks))

total = 0
for mark in marks:
    total += mark

print("Python Loop Total:", total)

df.to_csv("cleaned_students.csv", index=False)

print("\nCleaned dataset saved successfully!")