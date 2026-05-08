import pandas as pd
from sklearn.linear_model import LogisticRegression
import pickle

df = pd.read_csv("loan.csv")

# Split
X = df[["Income", "CreditScore"]]
y = df["Approved"]

model = LogisticRegression()
model.fit(X,y)

#Save the model
pickle.dump(model, open("loan_model.pkl","wb"))

print("Model trained and saved successfully!")
