Predictive Analytics Introduction

Descriptive Analytics.
    That means we analyzed past data.
    We answered questions like:
        What happened?
        How many sales happened?
        Which product sold the most?

    But today we move to the next level.
    Today we start Predictive Analytics.
    Predictive Analytics helps us answer: What is likely to happen in the future

Learning Objectives
    Understand PA
    Understand difference between Descriptive vs Predictive A
    Learn where PA is used in business
    Identify real-world prediction problems

What is Predictive Analytics?
    Predictive Analytics uses:
        Historical Data
        Statistics
        Machine Learning

    to predict future outcomes.

    Predictive Analytics = Using past data to predict future events


An online shopping company wants to know:
    Which customers are likely to buy again?
    Using past purchase data, the system predicts future buyers.

Example 2 – Netflix / YouTube
    When you open Netflix or YouTube, you see recommended videos.
    That is predictive analytics predicting:What you are likely to watch next.

Example 3 – Banking
    Banks predict:
        Which customers may default loans
        Which customers may leave the bank

Types of Analytics (Very Important)
Type	Question
Descriptive	What happened?
Diagnostic	Why did it happen?
Predictive	What will happen?
Prescriptive	What should we do?        


Real Business Use Cases

Sales Forecasting
    Companies predict:
        Next month's sales

    Helps in:
        Inventory planning
        Marketing planning
    
Customer Churn Prediction
    Telecom companies predict
        Which customers may leave service

    Then they offer discounts or offers to retain them.

Fraud Detection
    Banks predict suspicious transaction
    If card is used in India and USA withing 10 minutes, system detects fraud

Healthcare Predictions
    Hospitals predict   
        disease Risk
        patient recovery probability

    
Simple Python Prediction Example

    Suppose we have sales data.

    import pandas as pd
    data = {
        "Month":[1,2,3,4,5],
        "Sales":[100,120,130,150,170]
    }

    df = pd.DataFrame(data)
    print(df)

    From this pattern we can predict:
    Month 6 sales may be around 190 – 200

    This is a basic predictive insight.


Real Dataset Example

    Create dataset:

    CustomerID,Age,MonthlySpend,WillPurchase
    1,25,200,Yes
    2,35,500,Yes
    3,22,100,No
    4,40,600,Yes
    5,30,150,No

    This dataset can help predict:
        Whether a new customer will purchase or not


Predictive Analytics Process
    Step 1 → Collect Data
    Step 2 → Clean Data
    Step 3 → Analyze Data
    Step 4 → Build Model
    Step 5 → Predict Future    































