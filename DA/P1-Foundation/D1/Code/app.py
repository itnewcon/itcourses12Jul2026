import pandas as pd

data = {
    "Product" : ["Laptop", "Mobile", "Tablet", "Laptop", "Mobile"],
    "Sales": [50000, 30000, 15000, 60000, 35000]
}

df = pd.DataFrame(data)

print(df)

df.head(5)

df.tail(3)

print("Total Sales:",df["Sales"].sum())
print("Average Sales:",df["Sales"].mean())
print("Minimum :", df["Sales"].min )