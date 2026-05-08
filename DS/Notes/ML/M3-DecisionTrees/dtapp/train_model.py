import pandas as pd
import pickle
from sklearn.tree import DecisionTreeClassifier
from sklearn.preprocessing import LabelEncoder
from sklearn.metrics import accuracy_score, confusion_matrix
import seaborn as sns
import matplotlib.pyplot as plt

# STEP 1: Load Dataset
df = pd.read_csv("computer_sales.csv")
print("\nOriginal Dataset:")
print(df)

# STEP 2: Label Encoding (Text → Numbers)
label_encoders = {}

for column in df.columns:
    le = LabelEncoder()
    df[column] = le.fit_transform(df[column])
    label_encoders[column] = le

print("\nEncoded Dataset:")
print(df)

# STEP 3: Separate Inputs and Output
X = df[['Age', 'Income', 'Student']]   # Features
y = df['Buys_Computer']                # Target

print("\nShape of X:", X.shape)  # 2D
print("Shape of y:", y.shape)   # 1D

# STEP 4: Create Decision Tree Model
model = DecisionTreeClassifier(criterion="entropy")
model.fit(X, y)

print("\nModel Training Completed")

# STEP 5: Predictions
y_pred = model.predict(X)

# STEP 6: Accuracy
accuracy = accuracy_score(y, y_pred)
print("\nAccuracy:", accuracy)

# STEP 7: Confusion Matrix
cm = confusion_matrix(y, y_pred)
print("\nConfusion Matrix:\n", cm)

# STEP 8: Plot Confusion Matrix
sns.heatmap(cm, annot=True, fmt='d', cmap='Blues')
plt.title("Decision Tree - Confusion Matrix")
plt.xlabel("Predicted")
plt.ylabel("Actual")
plt.savefig("confusion_matrix.png")
plt.close()

print("\nConfusion Matrix saved as confusion_matrix.png")

# STEP 9: Save Model & Encoders
pickle.dump(model, open("model.pkl", "wb"))
pickle.dump(label_encoders, open("label_encoders.pkl", "wb"))

print("\nmodel.pkl and label_encoders.pkl saved successfully!")