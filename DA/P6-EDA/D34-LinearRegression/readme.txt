Linear Regression Step by Step build

Yesterday we understood the concept of Regression.

Today we will build our first prediction model using Python.

We will use a ML library called Scikit-learn

we will train a model that can predict salary based on experience.

Learning Objectives:
    Understand Linear Regression model
    Learn how to load dataset
    Train regression model
    Make predictions
    Visualize regression line

Dataset Used

    We will use a simple dataset:

    salary_data.csv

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

    This dataset represents:

    Experience: years of experience
    Salary: employee salary


Create project folder:  linearmodel
    create salary.csv file and put it inside folder
    terminal and run:
        python -m venv venv
        venv\scripts\activate

        pip install pandas matplotlib scikit-learn

    create a file: model.py
        import pandas as pd
        import matplotlib.pyplot as plt
        from sklearn.linear_model import LinearRegression


        Note:
            pandas → data loading
            matplotlib → charts
            LinearRegression → prediction model

    Load Dataset
            df = pd.read_csv("salary_data.csv")

            print(df.head())

            Expected output:

            Experience	Salary
            1	        30000
            2	        35000
            3	        40000            

    Define Variables
        Machine learning uses:

        X → Independent variable
        Y → Target variable

        X = df[["Experience"]]
        Y = df["Salary"]

        Explain:

        Experience → input
        Salary → predicted value

    Create Model
        model = LinearRegression()

        This creates a linear regression model object.

    Train Model
        model.fit(X, Y)

        This step is called model training.

        The model learns:
            Experience → Salary relationship.

    Predict Salary
        Predict salary for 12 years experience.
        prediction = model.predict([[12]])
        print("Predicted Salary:", prediction)

        Example output:
            Predicted Salary: 90000
        Explain:
            Model used past data to predict salary. 

    Visualize Regression Line
        plt.scatter(X, Y)

        plt.plot(X, model.predict(X))

        plt.xlabel("Experience")
        plt.ylabel("Salary")

        plt.title("Salary Prediction Model")

        plt.show()

        Explain:

        Dots → actual data
        Line → predicted trend

    What Model Learned

        The model discovered:

        More experience → higher salary.

        This is the regression relationship.        


Task 1 – Train Model
    1 Create salary dataset
    2 Load using pandas
    3 Train regression model

Task 2 – Predict Values
    Predict salary for:
        11 years experience
        15 years experience

Task 3 – Visualization
    Create:
        Scatter plot
        Regression line