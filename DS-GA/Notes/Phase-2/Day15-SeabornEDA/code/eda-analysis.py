import seaborn as sns 
import pandas as pd 
import matplotlib.pyplot as plt 
df = pd.read_csv("students.csv") 
corr = df.select_dtypes(include='number').corr() 
sns.heatmap(corr, annot=True) 
plt.show()