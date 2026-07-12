Project: Loan Approval Prediction


Learning Objectives

Understand complete ML lifecycle
Load real-world dataset
Clean data
Perform feature engineering
Train multiple models
Tune hyperparameters
Evaluate model performance
Make predictions on new data
Prepare project for interviews and portfolio


we learned:
    Data Cleaning
    Feature Engineering
    Classification Models
    Evaluation Metrics
    Hyperparameter Tuning

Now we combine everything into one project.

Project Problem Statement:

A finance company wants to predict whether a customer's 
loan application should be approved or rejected.


Goal: Reduce bad loans
Improve approval decisions
Automate loan screening process

ML Lifecycle Recap

Problem Understanding
↓
Collect Data
↓
Data Cleaning
↓
Feature Engineering
↓
Train Model
↓
Evaluate Model
↓
Tune Model
↓
Predict New Data
↓
Deploy / Present

Step 1 – Create Dataset
    import pandas as pd

    data = {
        "Income":[25000,50000,60000,45000,
                80000,30000,70000,65000],

        "LoanAmount":[100000,200000,150000,
                    120000,250000,90000,
                    180000,160000],

        "CreditScore":[650,720,700,680,
                    780,620,740,710],

        "Education":[
            "Graduate",
            "Graduate",
            "Graduate",
            "Not Graduate",
            "Graduate",
            "Not Graduate",
            "Graduate",
            "Graduate"
        ],

        "Approved":[
            0,1,1,0,
            1,0,1,1
        ]
    }

    df = pd.DataFrame(data)

    print(df.head())


Step 2 – Data Cleaning
    First we check missing values and duplicates
    
    print(df.isnull().sum())
    print(df.duplicated().sum())


Step 3 – Feature Engineering
    Convert categorical columns.

        df = pd.get_dummies(
            df,
            columns=["Education"],
            drop_first=True
        )

        print(df.head())

    Machine Learning models need numbers.


Step 4 – Split Features and Target
    X = df.drop(
        "Approved",
        axis=1
    )

    y = df["Approved"]   

Step 5 – Train-Test Split
   from sklearn.model_selection import train_test_split

    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.2,
        random_state=42
    ) 

Step 6 – Feature Scaling
    from sklearn.preprocessing import StandardScaler

    scaler = StandardScaler()

    X_train = scaler.fit_transform(
        X_train
    )

    X_test = scaler.transform(
        X_test
    )

Step 7 – Train Model

    Use Random Forest.

    from sklearn.ensemble import RandomForestClassifier

    model = RandomForestClassifier()

    model.fit(
        X_train,
        y_train
    )

Step 8 – Predict
    predictions = model.predict(
        X_test
    )

    print(predictions)

Step 9 – Evaluate Model
    from sklearn.metrics import (
        accuracy_score,
        classification_report
    )

    accuracy = accuracy_score(
        y_test,
        predictions
    )

    print("Accuracy:")

    print(accuracy)

    print(
        classification_report(
            y_test,
            predictions
        )
    )


Predict new customer.
    new_customer = [[
        55000,
        140000,
        720,
        1
    ]]

    new_customer = scaler.transform(
        new_customer
    )

    prediction = model.predict(
        new_customer
    )

    print(prediction)




