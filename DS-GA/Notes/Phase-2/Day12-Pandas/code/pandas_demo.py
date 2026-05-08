import pandas as pd

df = pd.read_csv("students.csv")
print(df)

print("First 5 : head()")
print( df.head() )   # first 5

print("Last 5 : tail()")
print(df.tail() )    # last 5

print( df.describe() )