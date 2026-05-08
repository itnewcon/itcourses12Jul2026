Regression Basics

Regression helps us answer questions like:
    What will next month's sales be?
    How will advertising affect revenue?
    How does experience affect salary?

    Regression helps us understand the relationship between 
    variables and make predictions

Learning Objectives:
    Understand what regression is
    Understand dependent vs independent variables [features and target]
    Learn linear regression concept
    Understand real-world regression use cases
    Perform a simple prediction example

What is Regression?
    Regression is a statistical method used to predict a numeric value.
    It finds the relationship between two variables.    

    Regression = Predicting a number/value based on other variables. 

Example 1 – Salary Prediction

Suppose we have data:

Experience (Years)	Salary
1	                30,000
2	                35,000
3	                40,000
4	                50,000
5	                55,000     


What salary should a person with 6 years experience get?
Regression helps us predict that.

Types of Variables

    Regression works with two types of variables.

    Independent Variable (X) : Features [ SqFt House, Location House, Age of the house...]
    Input variable.

    Example:
        Experience
        Advertising spend
        Age

Dependent Variable (Y)
    Output variable we want to predict.
    Example:
        Salary
        Sales
        Revenue

    Example
    Variable	    Type
    Experience	    Independent (X)
    Salary	        Dependent (y)


Linear Regression Concept

    The simplest regression is Linear Regression.
    It assumes relationship is a straight line.

    Formula: Y = a + bX

    a = intercept
    b = slope
    X your input

    If experience increases → salary increases.
    This relationship forms a line.



    X axis → Experience
    Y axis → Salary

    Points form a line.
    Regression finds the best fitting line.    


Sales Prediction
    Predict sales based on:
        Advertising budget
        Marketing spend

House Price Prediction
    Predict house price based on:
        Size
        Location
        Number of rooms            

Demand Forecasting
    Predict product demand based on:
        season
        marketing
        past sales

Python Example (Simple Regression Dataset)
    import pandas as pd

    data = {
        "Experience":[1,2,3,4,5],
        "Salary":[30000,35000,40000,50000,55000]
    }

    df = pd.DataFrame(data)

    print(df)        


    import matplotlib.pyplot as plt

    plt.scatter(df["Experience"], df["Salary"])

    plt.xlabel("Experience")
    plt.ylabel("Salary")

    plt.title("Experience vs Salary")

    plt.show()

Output:

Experience	Salary
1	30000
2	35000
3	40000
4	50000
5	55000


Example Dataset for Practice

Create CSV file:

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


Load Dataset
    import pandas as pd

    df = pd.read_csv("salary_data.csv")

    print(df.head())


Regression vs Classification

Very important concept.

Model	        Output
Regression	    Numeric value
Classification	Category


Regression → Predict salary
Classification → Predict Yes/No purchase

It helps us understand relationships between variables and predict future values.