Regularization (Ridge and Lasso)

Learning Objectives
    Understand the Overfitting problem
    Learn Regularization concept
    Understand L1 vs L2 regularization
    Learn difference between Ridge & Lasso Regression
    Apply Ridge and Lasso models in Python
    Compare model coefficients and performance


In the previous session, we saw that:
    Higher degree models can overfit
    Model performs well on training but fails on new data

    So how do we fix this ?
        we use regularization

    regularization helps us:
        Reduce overfitting
        Simplify model
        Improve generalization
    
    Companies use regularization to build robust ML models.


Overfitting Problem
    Overfitting happens when:
        Model leanrs noise
        Too complex
        High accuracy on training
        Poor performance on test data

What is Regularization ?
    Regularization adds a penalty to the model
        Penalizes large coefficients
        Keeps model simple


L1 vs L2 regularization
    L1 regularization (Lasso)
        Adds penalty = sum of absolute values
        |w1| + |w2| + |w3|

        Can make coefficients = 0
        Performs feature selection

    L2 Regularization (Ridge)

        Adds penalty = sum of squares
            w1² + w2² + w3²

        Reduces coefficients
        Does not make them zero

    Ridge vs Lasso

    | Feature           | Ridge        | Lasso           |
    | ----------------- | ------------ | --------------- |
    | Penalty           | L2           | L1              |
    | Coefficients      | Small values | Can become zero |
    | Feature Selection | No           | Yes             |






Hands-On Practical


Now we will apply Linear, Ridge, and Lasso regression and compare them.

# Step 1 - import libraries
import numpy as np
import pandas as pd
from sklearn.linear_model import LinearRegression, Ridge, Lasso
from sklearn.metrics import r2_score

# Step 2 - Create Dataset
data = {
    "Experience": [1, 2, 3, 4, 5, 6],
    "Education": [1, 2, 2, 3, 3, 4],
    "Hours": [40, 45, 50, 55, 60, 65],
    "Salary": [30000, 40000, 50000, 60000, 70000, 80000]
}

df = pd.DataFrame(data)

X = df[ ["Experience","Education","Hours"] ]
y = df["Salary"]

# Linear Regression
# It may have large coefficients
lin_model = LinearRegression()
lin_model.fit(X,y)
lin_pred = lin_model.predict(X)

# Ridge regression
# Ridge reduces values
ridge_model = Ridge(alpha=1.0)
ridge_model.fit(X,y)
ridge_pred = ridge_model.predict(X)

# Lasso Regression
# Lasso may make some coefficients 0
lasso_model = Lasso(alpha=1.0)
lasso_model.fit(X, y)
lasso_pred = lasso_model.predict(X)

# Compare R² scores
print("Linear R²", r2_score(y,lin_pred))
print("Ridge R²", r2_score(y,ridge_pred))
print("Lasso R²", r2_score(y,lasso_pred))

# Compare Coefficients
print(" Linear Coefficients:",lin_model.coef_)
print(" Ridge Coefficients:",ridge_model.coef_)
print(" Lasso Coefficients:",lasso_model.coef_)



Notes:

# Which feature is most important
# Which model is more stable

# Ridge = Shrinks coefficients
# Lasso = Removes unnecessary features

Regularization is used in:
    • Feature selection
    • Preventing overfitting
    • High-dimensional datasets

Which model performs best?
Which model reduces overfitting?
Which model removes features?

Summary:
    We learned:
        Overfitting problem
        Regularization concept
        L1 vs L2
        Ridge vs Lasso
        Applied models in Python
        Compared performance

    Regularization is very important for building strong and generalizable models






















