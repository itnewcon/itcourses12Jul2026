import pandas as pd

data = {
    "Name": ["A","B","C"],
    "Marks": [89,90,92]
}

#df = pd.read_csv("abc.csv")
df = pd.DataFrame(data)

print(df)
print(df.head())
print(df.head(2))
print(df.tail(2))

print("Average:",df["Marks"].mean())
print("Std:",df["Marks"].std())

# Standard Deviation is LOW - Data is Clean and close to the mean
# High - Outliers
