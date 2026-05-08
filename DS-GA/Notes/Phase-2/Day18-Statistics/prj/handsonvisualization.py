import seaborn as sns
import matplotlib.pyplot as plt

import pandas as pd

df = pd.read_csv("students.csv")

sns.histplot(df["Marks"])

plt.title("Marks Distribution")
plt.show() 