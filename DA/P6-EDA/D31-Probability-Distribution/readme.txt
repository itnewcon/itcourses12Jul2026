Probability and Distribution

Until now we analyzed past data
Today we learn how to measure uncertainty
In business, we never know the future with uncertainty
We use Probability to measure chances

We use Distributions to understand how data behaves
This is the foundation of:
    Predictive Analytics
    Machine Learning
    Risk Analysis
    Forecasting

Learning Objectives
    Understand Probability basics
    Calculate simple probabilities
    Understand probability distribution
    Understand Normal Distribution

What is probability ?
    Probability = Chance of an event happening
    0 -> Impossible
    1 - Certain

        P(Event) = Fav outcomes / total outcomes

Example 1 - Dice
    if you roll a dice:
        what is probability of getting 3 ?
        total outcomes = 6
        fav outcomes = 1

        P(3) = 1/6 = 0.167


    Python Example:
        favorable = 1
        total = 6

        probability = favorable / total
        print("Probability:", probability)


    Business Example:
        Out of 100 customers,
        20 customers purchased product.
        P(purchase) = 20/100 = 0.20 (20%)

        This helps in:
            Sales forecasting

Types of Probability
    Theoretical Probability
        Based on formula (like dice)


    Experimental Probability
        Based on real data

        Example:
            Out of 500 website visitors, 50 bought product
            Probability = 50 / 500 = 0.10    


    Probability Distribution
        A probability distribution shows:
            All possible outcomes
            their probabilities


    Sales Probability
    Sales Amount	Probability
    100	            0.2
    200	            0.5
    300	            0.3

    Total probability must = 1        


Normal Distribution
    Also called Bell Curve

    Characteristics:
        Symmetrical
        Mean = Median = Mode
        Most data near average

    Exam marks
    Employee performance


    Python – Normal Distribution Example
    import numpy as np
    import matplotlib.pyplot as plt

    data = np.random.normal(50, 10, 1000)

    plt.hist(data, bins=30)
    plt.title("Normal Distribution")
    plt.show()        

Understanding Standard Deviation in Normal Distribution

In normal distribution:

    68% data lies within 1 standard deviation

    95% within 2 standard deviations

    99.7% within 3 standard deviations

    This is called the 68-95-99.7 Rule


Business Use Case
Suppose:
    Average monthly sales = 50,000
    Standard deviation = 5,000

    Most months sales will be between:

    45,000 – 55,000

    This helps in forecasting and planning.

Practical Dataset Example

Create this dataset:

CustomerID,PurchaseAmount
1,120
2,150
3,100
4,180
5,130
6,160
7,140
8,170
9,110
10,150

Save as: purchase.csv


Load and Analyze
    import pandas as pd

    df = pd.read_csv("purchase.csv")

    print("Mean:", df["PurchaseAmount"].mean())
    print("Standard Deviation:", df["PurchaseAmount"].std())

Assignment – Probability & Distribution
    Task 1 – Basic Probability

    If 30 out of 200 customers returned product,
    Find probability of return.


    Task 2 – Dataset Analysis
        Load purchase.csv
        Find:
            Mean, STD, Plot histogram

    # Task 1
    prob_return = 30 / 200
    print("Return Probability:", prob_return)

    # Task 2
    import pandas as pd
    import matplotlib.pyplot as plt

    df = pd.read_csv("purchase.csv")

    print("Mean:", df["PurchaseAmount"].mean())
    print("Std Dev:", df["PurchaseAmount"].std())

    plt.hist(df["PurchaseAmount"], bins=5)
    plt.title("Purchase Distribution")
    plt.show()            