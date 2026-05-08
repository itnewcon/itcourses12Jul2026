Model Evaluation

Yesterday we built our first prediction model using Linear Regression.

How good is our model?
If the model predicts wrong values, it is useless.

So today we learn how to evaluate machine learning models.

We will learn three important evaluation metrics:
    R² Score

    MAE (Mean Absolute Error)

    RMSE (Root Mean Squared Error)”


Learning Objectives
    Understand model evaluation
    Learn R² score
    Learn MAE
    Learn RMSE
    Evaluate regression models in Python

Why Model Evaluation is Important
    Suppose a model predicts house price.

    Actual Price = ₹50,00,000
    Predicted Price = ₹20,00,000

    Prediction is completely wrong.

    So we need a way to measure prediction error.


Example Dataset

We will again use the salary dataset.

Experience,Salary
1,30000
2,35000
3,40000
4,45000
5,50000
6,60000
7,65000
8,70000
9,75000
10,80000

Step 1 – Import Libraries
    import pandas as pd
    from sklearn.linear_model import LinearRegression     # prediction model
    from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score   # r2_score ? model accuracy


Step 2 – Load Dataset
    df = pd.read_csv("salary_data.csv")

    X = df[["Experience"]]
    Y = df["Salary"]

Step 3 – Train Model
    model = LinearRegression()

    model.fit(X, Y)

Step 4 – Make Predictions
    predictions = model.predict(X)

    Now the model predicts salary for each row.


MAE - mean_absolute_error
    MAE = Average of Absolute prediction errors

    MAE = (1/n) SUM (Actual - Predicted)

    Lower MAE = Better model

    mae = mean_absolute_error(Y, predictions)
    print("MAEK:",mae)

RMSE – Root Mean Squared Error

    RMSE penalizes large errors more strongly.    
    RMSE = Sqrt ( mae )

    import numpy as np
    rmse = np.sqrt(mean_squared_error(Y, predictions))
    print("RMSE:", rmse)

R² Score
    how well the model explains the data
    0 -> poor
    1 -> perfect

    r2 = r2_score(Y, predictions)
    print("R2 Score:", r2)     

    R2 Score = 0.95
        Meaning:
        Model explains 95% of data variation.       

Comparison Summary
    Metric	        Meaning	            Ideal Value
    MAE	            Average error	    Low
    RMSE	        Error with penalty	Low
    R²	            Model accuracy	    Close to 1

Suppose an e-commerce company predicts monthly sales.
    If:
        MAE = 500 units
        That means prediction error ≈ 500 units.
        Company decides if this accuracy is acceptable.    