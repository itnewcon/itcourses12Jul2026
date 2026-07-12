import pandas as pd

df = pd.read_csv("employee.csv")

print("Employee Data")
print(df.head())

print("Average Salary:")
print(df["salary"].mean())

print("Max Salary:")
print(df["salary"].max())

print("Min Salary:")
print(df["salary"].min())

print("Total Salary:")
print(df["salary"].sum())
