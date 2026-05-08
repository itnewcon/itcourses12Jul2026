Classification Models

In the last few sessions we built regression models that predict numeric values like salary or sales.
But many real-world problems require predicting categories instead of numbers.

For example:
    Will a customer buy a product? (Yes/No)
    Is an email spam or not spam?
    Will a patient have a disease or not?
    These types of problems are solved using Classification Models.”

Learning Objectives
    Understand Classification problems
    Learn difference between regression and classification
    Understand common classification models
    learn business use cases
    Prepare for logistic regression


What is Classification?
    Classification is a machine learning technique used to predict categories or classes.

    Simple Definition

    Classification =
        Predicting a label or category

    Examples:
        Input	        Prediction
        Email text	    Spam / Not Spam
        Customer data	Buy / Not Buy
        Medical data	Disease / No Disease


Regression vs Classification
Feature	    Regression	        Classification
Output	    Numeric value	    Category
Example	    Salary prediction	Spam detection
Example	    Sales forecast	    Fraud detection

Example
    Regression:
    Predict salary → ₹50,000

    Classification:
    Predict loan approval → Approved / Rejected

Types of Classification    
    Binary Classification
        Only two classes.

        Examples:
            Yes / No
            Spam / Not Spam
            Fraud / Not Fraud

    Multi-Class Classification
        More than two categories.

        Examples:
        Customer rating → Good / Average / Bad
        Product category → Electronics / Fashion / Grocery   


Real Industry Use Cases
    Spam Detection

    Email services like Gmail classify:
        Spam vs Not Spam.

    Customer Churn Prediction
        Companies predict:
            Will customer leave service?
            Yes / No   

    Fraud Detection
        Banks detect:
            Fraudulent transactions.

    Medical Diagnosis
        Predict disease:
            Diabetes
            Heart disease                

Example Dataset

    Customer purchase prediction.

    CustomerID,Age,Income,BoughtProduct
    1,25,30000,No
    2,35,60000,Yes
    3,22,25000,No
    4,40,80000,Yes
    5,30,50000,Yes
    6,28,35000,No

    Goal:
    Predict: Will the customer buy product?           


Load Dataset (Python)
    import pandas as pd
    df = pd.read_csv("customer_data.csv")
    print(df.head())

Independent vs Target Variables

    Input variables:
        Age
        Income

    Target variable:
        BoughtProduct

    X = df[["Age","Income"]]
    Y = df["BoughtProduct"]

    This prepares data for classification models.

Common Classification Algorithms

    Very important for students.

    Algorithm	            Use
    Logistic Regression	    Basic classification
    Decision Tree	        Rule-based prediction
    Random Forest	        Advanced prediction
    KNN	                    Similarity-based classification
    Naive Bayes	            Text classification

Visualization
    Plot customer data
        import matplotlib.pyplot as plt

        plt.scatter(df["Age"], df["Income"])

        plt.xlabel("Age")
        plt.ylabel("Income")

        plt.title("Customer Data")

        plt.show()    

What Happens in Classification
    Model learns patterns like:

        If income > 50000 → likely buy product
        If age < 25 → unlikely buy product

        These patterns help predict new data.

Assignment – Classification Thinking
    Task 1 – Identify Classification Problems

    Students must identify 5 classification problems.

    Example answers:
        Problem	Prediction
        Spam detection	Spam / Not Spam
        Fraud detection	Fraud / Legit
        Customer churn	Leave / Stay
        Loan approval	Approved / Rejected
        Disease prediction	Yes / No


    Task 2 – Dataset Understanding
        Load customer dataset
        Identify: Input variables
        Target variable

    Classification models are widely used in real-world applications like fraud detection, 
    spam filtering, and customer prediction.        

Logistic Regression is used when we want to predict Yes/No, True/False, 0/1 type outcomes.

If probability > 0.5 → Yes
If probability < 0.5 → No

Dataset for Practice

    Create this dataset:

    customer_data.csv

    Age,Income,BoughtProduct
    22,25000,0
    25,30000,0
    28,35000,0
    30,40000,1
    35,60000,1
    40,65000,1
    45,70000,1
    50,80000,1

    Where:

    0 = Did not buy
    1 = Bought product

Step 1 - Install library
    pip install scikit-learn pandas matplotlib

Step 2 – Import Libraries
    import pandas as pd
    from sklearn.linear_model import LogisticRegression
    from sklearn.metrics import accuracy_score     

    Library	            Purpose
    pandas	            data handling
    LogisticRegression	classification model
    accuracy_score	    model evaluation   


Step 3 – Load Dataset
    df = pd.read_csv("customer_data.csv")
    print(df)

Step 4 – Define Variables

    Input variables:
        Age
        Income

    Target variable:

    BoughtProduct
        X = df[["Age","Income"]]
        Y = df["BoughtProduct"]


Step 5 – Create Model
    model = LogisticRegression()

Step 6 – Train Model
    model.fit(X, Y)

    Model learns relationship between:
    Age + Income → Buying behavior

Step 7 – Make Prediction
    Predict for new customer:
        Age = 33
        Income = 50000

        prediction = model.predict([[33,50000]])
        print("Prediction:", prediction)

    Output:
        Prediction: [1]
        Meaning:
            Customer will buy the product.

Step 8 – Model Accuracy
    Check how accurate the model is.

    predictions = model.predict(X)
    accuracy = accuracy_score(Y, predictions)
    print("Accuracy:", accuracy)

    Example:
        Accuracy: 0.87

    Meaning:
        Model is 87% accurate.            

Real Industry Use Cases

    Logistic Regression is used in:

    Industry	            Use Case
    Banking	                Loan approval prediction
    Finance	                Fraud detection
    Marketing	            Customer purchase prediction
    Healthcare	            Disease prediction
    HR	                    Employee attrition prediction

Task 2 – Predict Outcomes

    Predict whether customer will buy:

    Customer A:

    Age = 29
    Income = 38000

    Customer B:

    Age = 45
    Income = 72000

    prediction = model.predict([[33,50000]])
    print("Prediction:", prediction)


Task 1 – Train Model
    Students must: Create customer dataset
    Train logistic regression model

    import pandas as pd
    from sklearn.linear_model import LogisticRegression
    from sklearn.metrics import accuracy_score

    df = pd.read_csv("customer_data.csv")

    X = df[["Age","Income"]]
    Y = df["BoughtProduct"]

    model = LogisticRegression()

    model.fit(X, Y)

    prediction = model.predict([[29,38000]])

    print("Prediction:", prediction)

    predictions = model.predict(X)

    accuracy = accuracy_score(Y, predictions)

    print("Accuracy:", accuracy)

Today we implemented our first classification model.

Logistic Regression is widely used in real-world predictive analytics.   


Day 32 – Predictive Analytics Intro
Day 33 – Regression Basics
Day 34 – Linear Regression
Day 35 – Model Evaluation
Day 36 – Classification Models
Day 37 – Logistic Regression