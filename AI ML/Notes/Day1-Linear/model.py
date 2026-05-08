# Predict whether a student will pass based on study hours

# 1. install required libraries
# 2. create sample data
# 3. train ML model
# 4. Predict output

import pandas as pd
from sklearn.linear_model import LinearRegression

data = {
    'hours': [1,2,3,4,5],
    'result':[35,40,50,60,75]
}

df = pd.DataFrame(data)
print(df.head(3))

model = LinearRegression()
X = df[['hours']]   # features
y = df['result']    # target

print("Features:")
print(X)

print("Target: ")
print(y)

model.fit(X,y)
print("Model trained successfully.")

new_data = pd.DataFrame({'hours':[6]})
print( model.predict(new_data))
