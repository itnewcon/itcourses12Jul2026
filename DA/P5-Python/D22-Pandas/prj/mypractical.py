import pandas as pd

data = pd.read_csv('abc.csv')

# show first 5
#print( data.head(3) )

# last five
# print( data.tail(2) )

#print( data.info() )

print( data.describe() )