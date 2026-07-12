import pandas as pd
from sklearn.linear_model import LinearRegression

data = {
    'Area': [1000, 1500, 2000, 2500],
    'Price': [50, 70, 90, 110]
}

df = pd.DataFrame(data)

X = df[['Area']]
y = df['Price']

model = LinearRegression()
model.fit(X, y)

prediction = model.predict([[1800]])

print("Predicted House Price:", prediction[0])