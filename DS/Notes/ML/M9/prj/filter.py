import pandas as pd

# read csv
df = pd.read_csv("spamreal.csv")

# keep only required columns
df = df[['label', 'text']]

# display dataframe
print(df.head(3))