Multiple Linear Regression

Learning Objectives
    Understsand Multiple Linear Regression
    Learn difference between Simple vs Multiple Regression
    Work with Multiple input features
    Train model using real dataset
    Evaluate model using MSE & R²
    Interpret feature impact on prediction


Topic Introduction
    We learned Simple linear regression with one input.

    Today we move to:
        Multiple Linear Regression

    In real-world problems, one input is not enough
        House Price depends on:
            • Area
            • Number of bedrooms
            • Location

        companies use multiple variables to make accurate predictions

What is Multiple Linear Regression?
    Multiple Linear Regression uses more than one input variable to predict output.

    Equation
        y = b0 + b1x1 + b2x2 + b3x3 + ...    

        x1, x2 = input features
        b1, b2 = coefficients
        y = predicted value

    Example

        House Price Prediction:
            Price = b0 + b1*(Area) + b2*(Bedrooms) + b3*(Age)        

    Simple vs multiple regression

        Feature	    Simple	            Multiple
        Inputs	    1	                Multiple
        Example	    Marks vs Hours	    Price vs Area + Rooms


Hands-On Practical
    Now we will build a real dataset model step by step.

    Step 1 - Create CSV Dataset
        Save as house_data.csv
            Area,Bedrooms,Age,Price
            500,1,10,100000
            800,2,8,150000
            1000,2,5,200000
            1200,3,7,250000
            1500,3,3,300000
            1800,4,2,350000
            2000,4,1,400000
            2200,5,1,450000



    Step 2 - model.py
        import pandas as pd
        from sklearn.model_selection import train_test_split
        from sklearn.linear_model import LinearRegression
        from sklearn.metrics import mean_squared_error, r2_score

        df = pd.read_csv("house_data.csv")
        print("Dataset:", df.head())

        # Define input (X)  and output (y)
        X = df[ ["Area","Bedrooms","Age"] ]
        y = df["Price"]

        # train_test_split
        X_train, X_test, y_train, y_test = train_test_split( X, y, test_size=0.2, random_state=42)

        # Create model
        model = LinearRegression()

        # Train model
        model.fit(X_train,y_train)

        # Predict value
        predictions = model.predict(X_test)

        print("\nPredicted Prices:",predictions)
        print("\nActual Prices:",list(y_test))

        # Evaluate model
        mse = mean_squared_error(y_test, predictions)
        r2 = r2_score(y_test,predictions)

        print("\nMSE:",mse)
        print("R2 Score",r2)

        # coefficients
        print("\n Model coefficients:")
        print("Area:",model.coef_[0])
        print("Bedrooms:",model.coef_[1])
        print("Age:",model.coef_[2])



    Note:
        Coefficients show importance of each feature
        Higher value → more impact

    Which feature affects price the most ?
    Does age increase or decrease price ?

    Multiple inputs improve accuracy
    Model learns relationships between variables
    Coefficients explain feature importance


Multiple Linear Regression is used in:

    • Real estate pricing
    • Sales prediction
    • Marketing analytics


Assignment:
    Predict Salary using Multiple Inputs
    Dataset Example
        data = {
            "Experience": [1, 2, 3, 4, 5],
            "EducationLevel": [1, 2, 2, 3, 3],
            "HoursPerWeek": [40, 45, 50, 55, 60],
            "Salary": [30000, 40000, 50000, 65000, 80000]
        }

    Create DataFrame
    Train model
    Predict salary
    Evaluate using MSE & R²
    Interpret coefficients


    Which factor impacts salary most?
    Is model accurate?


    Add more features
    Try different datasets

Summary:
    We learned:
        Multiple Linear Regression
        difference from simple regression
        Worked with real dataset
        trained and evaluated model
        Interpreted coefficients

    Now you can handle real-world prediction problems with multiple inputs.







