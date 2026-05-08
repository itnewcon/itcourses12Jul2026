import pandas as pd
import pickle
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, precision_score, recall_score, confusion_matrix
import seaborn as sns
import matplotlib.pyplot as plt

df = pd.read_csv("dataset.csv")

X = df[['StudyHours','Attendance']]
y = df['Result']

X_train, X_test, y_train, y_test = train_test_split(X,y,test_size=0.3, random_state=42)

model = LogisticRegression()
model.fit(X_train, y_train)

y_pred = model.predict(X_test)

acc = accuracy_score(y_test,y_pred)  # how many correct predictions overall
precision = precision_score(y_test,y_pred) # when model predicted PASS how many were actually PASS
recall = recall_score(y_test,y_pred) # Out of actual PASS cases, how many model caught
cm = confusion_matrix(y_test,y_pred) # Summary table correct and incorrect

print("Accuracy:",acc)
print("Precision:",precision)
print("Recall:",recall)
print("Confusion Matrix:",cm)

sns.heatmap(cm, annot=True, fmt='d')
plt.title("Confusion Matrix")
plt.xlabel("Predicted")
plt.ylabel("Actual")
plt.savefig("static/plots/confustion_matrix.png")
plt.close()

'''
Actual/Pred ->  0                                 1
0       3TN [correctly predicted fail]            1 FP Predicted Pass but actually Fail
1       0FN [predicted FAIL but actually PASS]    6 TP correctly predicted PASS
'''

pickle.dump(model,open("model.pkl","wb"))
print("Model Saved Successfully")