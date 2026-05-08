Learning Objectives
    Understand Classification problems
    Learn what is Logistic Regression
    Understand Sigmoid Function
    Learn difference between Linear vs Logistic Regression
    Build a classification model
    Predict Yes/No outcomes
    Evaluate model accuracy


    Till now, we worked with Regression algorithms that predict numbers like:
        House Price
        Salary
        Sales

        But many real-world problems are not about predicting numbers.
            Spam or Not Spam
            Pass or Fail
            Disease or No Disease
            Fraud or Genuine Transaction

        This type of problem is called: Classification   
        Today we will learn one of the most important classification algorithms:
            Logistic Regression

        Classification models for fraud detection, recommendation systems, and email filtering

What is Classification?
    Classification means predicting categories or classes   

    Examples
    Problem	            Output
    Email Detection	    Spam / Not Spam
    Student Result	    Pass / Fail
    Medical Diagnosis	Disease / No Disease    

What is Logistic Regression?
    Logistic Regression is a Machine Learning algorithm used for classification problems
       Output is usually:
            0 or 1
            Yes or No
            True or False

Linear vs Logistic Regression
    Feature	    Linear Regression	Logistic Regression
    Output	    Continuous value	Category
    Example	    Salary Prediction	Pass/Fail Prediction   

Sigmoid Function
    Sigmoid Function

    Formula:
        f(x) = 1 / (1 + e^-x)


    Converts output between 0 and 1
    Represents probability

    0.9 → High chance of passing
    0.1 → Low chance of passing

Hands-On Practical    

Now we will build a simple Pass/Fail prediction model

Step 1 – Install Required Library
    create a new folder
        marks
    
    open this folder in vscode

    open terminal
        > python -m venv venv
        > ./venv/Script/activate
        > pip install scikit-learn pandas

    create a model.py
        import pandas as pd
        from sklearn.linear_model import LogisticRegression
        from sklearn.model_selection import train_test_split
        from sklearn.metrics import accuracy_score

        data = {
            "StudyHours": [0, 1, 2, 3, 4, 5, 6, 7, 8, 9],
            "Pass": [0, 0, 0, 0, 1, 1, 1, 1, 1, 1]
        }

        df = pd.DataFrame(data)
        print(df.head(5))

        X = df[["StudyHours"]]
        y = df["Pass"]

        X_train, X_test, y_train, y_test = train_test_split( X, y, test_size=0.2, random_state=42)

        model = LogisticRegression()

        model.fit(X_train, y_train)

        predictions = model.predict(X_test)

        print("Predictions:", predictions)
        print("Actual:",y_test)

        accuracy = accuracy_score(y_test, predictions)
        print("accuracy_score is ",accuracy)


Notes: 0 = Fail   1=Pass
Logistic Regression predicts probability
Probability > 0.5 → Pass
Probability < 0.5 → Fail

Logistic Regression is used in:
    • Spam detection
    • Fraud detection
    • Medical diagnosis
    • Customer churn prediction