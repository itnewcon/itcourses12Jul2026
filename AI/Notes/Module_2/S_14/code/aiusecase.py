import pandas as pd
import matplotlib.pyplot as plt

data = {
    "Student": ["A", "B", "C"],
    "Marks": [50, 70, 90]
}

df = pd.DataFrame(data)

x = df["Student"]
y = df["Marks"]

plt.bar(x,y)
plt.show()

