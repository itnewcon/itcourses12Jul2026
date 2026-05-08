# Step 1: Import libraries
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression

# Step 2: Create simple dataset (DataFrame)
data = {
    "StudyHours": [1, 2, 3, 4, 5],
    "Marks": [50, 55, 65, 70, 80]
}

df = pd.DataFrame(data)

print("Full Dataset:\n")
print(df)

# Step 3: Separate input (X) and output (y)
X = df[["StudyHours"]]   # Independent variable
y = df["Marks"]          # Dependent variable

# Step 4: Split into training and testing data
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

print("\nTraining Data (X_train):\n", X_train)
print("\nTesting Data (X_test):\n", X_test)

# Step 5: Create and train model
model = LinearRegression()
model.fit(X_train, y_train)

# Step 6: Make predictions
predictions = model.predict(X_test)

