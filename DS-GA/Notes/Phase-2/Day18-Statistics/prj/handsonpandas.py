import pandas as pd

df = pd.read_csv("students.csv")

print("Average Marks:", df["Marks"].mean())
print("Median Marks:", df["Marks"].median())
print("Max Marks:", df["Marks"].max())
print("Min Marks:", df["Marks"].min())