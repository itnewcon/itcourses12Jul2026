import pandas as pd

data = {
    "Name": ["Amit", "Neha", "Raj"],
    "Marks": [65, 30, 85]
}

df = pd.DataFrame(data)
print(df)

df["Results"] = df["Marks"] >= 40
print(df.head())

