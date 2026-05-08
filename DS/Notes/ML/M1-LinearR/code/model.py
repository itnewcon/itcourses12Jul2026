import pandas as pd
from sklearn.linear_model import LinearRegression

# Create dataset
data = {
    "size_sqft": [1000, 1500, 2000, 2500, 3000],
    "price": [200000, 300000, 400000, 500000, 600000]
}

df = pd.DataFrame(data)
print(df)

X = df[["size_sqft"]]   # double brackets 2D, X features input
y = df["price"]     # Series 1D, y target output

# Train the Model
model = LinearRegression()
model.fit(X,y)

# x ? input
# y ? output
# m ? slope [ how much y changes when x increases by 1]
# m = 200  [ every 1 unit increases in x increase y by 200 ]
# b ? intercept [ the starting value of y when x = 0 ]
# model has learned price y =  m x + b 

# make prediction
new_size = pd.DataFrame({"size_sqft":[1700]})
predicted_price = model.predict(new_size)

print(f"Predicte Price for the house 1700 sqft is ", predicted_price[0], " $")
print("Slope (m) ", model.coef_[0])
print("Intercept (b) ", model.intercept_)

#Slope m meaning -> Each extra 1 sq.ft increases price of house by 200$