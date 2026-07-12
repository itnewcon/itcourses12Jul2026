import pandas as pd

data = {
        "Product": ["Laptop", "Mobile", "Tablet", "Laptop", "Mobile"],
        "Sales": [50000, 30000, 15000, 60000, 35000]
}

#df = pd.read_csv("")
df = pd.DataFrame(data)

print(df)

print("Total Sales:", df["Sales"].sum())
print("Average Sales:",df["Sales"].mean())
print("Minimum Sales:",df["Sales"].min())
print("Maximum Sales:",df["Sales"].max())