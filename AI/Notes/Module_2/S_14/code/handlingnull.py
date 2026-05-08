import pandas as pd

df = pd.DataFrame({
    'A': [1, None, 3],
    'B': [None, 5, 6]
})

df.fillna(0,inplace=True)

print(df.head())