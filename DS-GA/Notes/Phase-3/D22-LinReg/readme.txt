Simple Linear Regression
    Let us understand what we will learn.

    By the end of this session, you will be able to:
        1 understand Regression intuition
        2. learn equation of line y = mx + c
        3. understand Cost Function MSE
        4. Learn concept of Gradient Descent (basic idea)
        5. Build Linear Regression model
        6. Predict values and evaluate model using MSE and R²


In the last session, we built our first ML model.

Today we go deeper into one of the most important algorithms
    Simple Linear Regression

This is used to predict continuous values
    Examples:
        Predict house price [ sq feet  1000 feet price ?  1200 sq feet price ? ]
        Predict salary  [ experience 5 years what will be salary ?]
        Predict sales

Regression intuition
    Regression means finding a relationship between:
        Input(X)
        Output(y)

    Example:
        Study Hours -> Marks
        Area -> House Price

    Equation of Line:
        y = mx + c

        m is slope (change)
        c is intercept (starting value)
    
    Cost Function MSE
        model makes errors. We measure error using MSE.

        MSE = Average of (Actual - Predicted)²

        Lower MSE = Better model

    Gradient Descent
        Gradient Descent is used to:
            Reduce error
            Find best line
        
    It keeps adjusting slope (m) and intercept (c) to minimize error
    

Hands-on Practical
    Now we will build a House Price Prediction model
    
    Create a project folder.
    Open project folder in VSCode. [ file menu -> Open Folder -> Select Folder]
    Open Terminal:
        python -m venv venv
        ./venv/Scripts/activate
        pip install pandas scikit-learn matplotlib

    simple_linear.py

        import pandas as pd
        import matplotlib.pyplot as plt
        from sklearn.linear_model import LinearRegression
        from sklearn.metrics import mean_squared_error, r2_score


        data = {
            "Area": [500, 1000, 1500, 2000, 2500 ],
            "Price": [1000000, 2000000, 3000000, 4000000, 5000000]
        }

        df = pd.DataFrame(data)

        print( df.head() )

        # Separate Input & Output
        # Question Paper is x
        # Answer Paper is y

        x = df[["Area"]]
        y = df["Price"]

        # Craete Model
        model = LinearRegression()

        # Train model
        model.fit(x,y)

        # Predict Values
        predicted = model.predict(x)
        print("Predicted Prices:", predicted)

        # Calculate MSE and R²: How good are these predictions
        # y is teachers answer sheet
        # predicted is your answer sheet
        mse = mean_squared_error(y, predicted)
        r2 = r2_score(y, predicted)

        print("MSE: ",mse)
        # MSE measures error

        print("R² Score: ",r2)
        # R² shows accuracy (closer to 1 = better)

        # Plot Regression Line
        # Points -> Actual Data
        # Line => Predicted trend

        plt.scatter(x,y, label = "Actual Data")
        plt.plot(x, predictions, label="Regression Line")

        plt.xlabel("Area")
        plt.ylabel("Price")
        plt.title("House Price Prediction")

        plt.legend()
        plt.show()

Note: 
Regression is used in:
    • Real estate price prediction
    • Sales forecasting
    • Salary prediction
        Create DataFrame
        Train Linear Regression model
        Predict salary
        Calculate MSE & R²
        Prlot graph

        data = {
            "Experience": [1, 2, 3, 4, 5],
            "Salary": [30000, 40000, 50000, 60000, 70000]
        }

        Does experience increase salary ?
        How accurate is model ?

Summary:
    What is LinearRegression
    Equation of Line
    Cost Function (MSE)
    Gradient Descent Concept
    Built Prediction Model
    Visualized Regression line



Note:
    Interpretation of R² Values
    R² Value	Interpretation
    1.0	        Perfect prediction
    0.9+	    Very good model
    0.7–0.9	    Good model
    0.5–0.7	    Moderate
    < 0.5	    Weak model
    0	        No predictive power
    < 0	        Worse than baseline

