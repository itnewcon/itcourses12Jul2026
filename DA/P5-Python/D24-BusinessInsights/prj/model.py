import pandas as pd

df = pd.read_csv("sales.csv")
print(df)

# Total Sales
print( df['Sales'].sum() )

# Average Sales
print( df['Sales'].mean() )

# Highest Sale
print( df['Sales'].max() )


# Filtering Data

# Show only north region
print( df[ df["Region"] == "North" ] )

# Sales above 3000
print( df [ df['Sales'] > 3000 ] )


# GroupBy = Group Similar Data Together

# region wise total sales
df.groupby("Region")["Sales"].sum()

# Product-wise Total Sales
df.groupBy("Product")["Sales"].sum()

# Region-wise Average Sales
df.groupby("Region")["Sales"].mean()

# Multiple Aggregations
df.groupby("Region")["Sales"].agg(["sum","mean","count"])
# total sales, average sales, number of orders
#Which region has highest sales?
#Which product sells most?
#How many total orders?

