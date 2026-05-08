import pandas as pd
import pickle 
import matplotlib.pyplot as plt
from sklearn.linear_model import LogisticRegression

# Load Dataset
df = pd.read_csv("dataset.csv")
# print( df.head(3) )

# Separate input and output
#X = df.drop("Result",axis=1)
X = df[["StudyHours"]]
y = df["Result"]

# Check Shape
#print(" Shape of X: ", X.shape)
#print(" Shape of y: ", y.shape)

model = LogisticRegression()

# Train Model
model.fit(X,y)

print(" Model trained successfully!")

# Predict Probability
probability = model.predict_proba([[7]])
print("Probability of passing:",probability)
print("Fail: ",probability[0][0])
print("Pass: ",probability[0][1])
max_prob = max(probability[0])  # fail or pass
print(max_prob)

if max_prob == probability[0][1]:
    print("Result: PASS")
else:
    print("Result: FAIL")

# probability[0] [P(Fail)  P(Pass)]    
#         0    1 
# 0th row 10  20

# save model to file
pickle.dump(model, open("grade.pkl","wb"))
print("Model trained and saved successfully!")