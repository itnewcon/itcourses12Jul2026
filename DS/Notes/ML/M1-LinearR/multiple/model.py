import pandas as pd
from sklearn.linear_model import LinearRegression

df = pd.read_csv("data/Housing.csv")
print(df.head())

model= LinearRegression()

df=df.replace({"yes": 1, "no": 0})
df=df.replace({"furnishingstatus": {"furnished": 2, "semi-furnished": 1, "unfurnished": 0}})
#print(df.isna().sum())

#print(df.info())

#df = df["bedrooms"].fillna(df["bedrooms"].mean(), inplace=True)
#df = df["area"].fillna(df["area"].median(), inplace=True)

#print(df.head())

X= df.drop("price", axis=1)
print(X.head())

y= df["price"]
print(y.head())


model.fit(X, y)

# streamlit, flask, django
new_df= pd.DataFrame({
"area": [2500],
"bedrooms": [3],
"bathrooms": [1],
"stories": [2],
"mainroad": [1],
"guestroom": [0],
"basement": [0], 
"hotwaterheating": [0],
"airconditioning": [1],
"parking": [1],
"prefarea":[1],
"furnishingstatus": [2]})

pred_price= model.predict(new_df)
print(pred_price)

# model.fit - to train the model
# model.predict - to predict something that model hasn't seen before