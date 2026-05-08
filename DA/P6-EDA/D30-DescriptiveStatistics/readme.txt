
Descriptive Statistics (Variance, Standard Deviation)

How spread out is the data?

Two classes can have same average
one class may have very inconsistent

Than is where:
    Variance
    Standard Deviation

Learning Objectives
    Understand Variance
    Understand Standard Deviation
    Calculate manually
    Calculate using Python
    Interpret business Meaning

Why We Need Variance?

    Consider 2 classes:

    Class A: 70, 75, 80, 85, 90
    Class B: 40, 60, 80, 100, 120

    Both have mean ≈ 80

    But:
        Class A → Stable
        Class B → Highly spread

    So we need a measure of spread.


Variance
    Definition:
        Variance measures how far each value is from the mean.

    Formula (Simple Understanding):
        Find mean
        Subtract mean from each value
        Square the differences
        Take average


    Example
        Data: 10, 20, 30

        Mean = 20

        Differences:

        (10 - 20)² = 100
        (20 - 20)² = 0
        (30 - 20)² = 100

        Variance = (100 + 0 + 100) / 3 = 66.67


    Standard Deviation
        Standard Deviation = √ Variance
        It gives spread in original units.

        If Variance = 66.67

        Standard Deviation = √66.67 ≈ 8.16



    Business Meaning
        Low Standard Deviation → Stable performance
        High Standard Deviation → Inconsistent performance


    Used in:
        Sales analysis
        Risk analysis
        Quality control
        Stock market
        employee performance
    

Step 1 – Create Dataset
    import pandas as pd

    data = [70, 75, 80, 85, 90]
    df = pd.Series(data)


Step 2 – Calculate Variance
    print("Variance:", df.var())

Step 3 – Calculate Standard Deviation
    print("Standard Deviation:", df.std())    


Real Dataset Practice

    Use this:

    Employee,Salary
    A,25000
    B,26000
    C,27000
    D,28000
    E,100000

    Save as: salary.csv


Load & Analyze
    df = pd.read_csv("salary.csv")

    print("Mean Salary:", df["Salary"].mean())
    print("Variance:", df["Salary"].var())
    print("Standard Deviation:", df["Salary"].std())


Mean increases
Standard deviation becomes high
Data becomes skewed

High Standard Deviation means salaries are not evenly distributed


import matplotlib.pyplot as plt

plt.hist(df["Salary"])
plt.title("Salary Distribution")
plt.xlabel("Salary")
plt.ylabel("Frequency")
plt.show()