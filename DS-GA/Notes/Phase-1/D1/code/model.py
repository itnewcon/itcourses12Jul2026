import pandas as pd
from sklearn.linear_model import LinearRegression

data = {
    "X": [1,2,3,4],
    "y": [2,4,6,8]
}

df = pd.DataFrame(data)

X = df[["X"]]
y = df["y"]

model = LinearRegression()
model.fit(X, y)

new_data = pd.DataFrame({"X":[5]})

prediction = model.predict(new_data)

print("Prediction:", prediction)