Day 18 – Statistics Basics
    Theory
        Mean, Median
        Variance
        Standard deviation

    Hands-on
        Calculate using Python

    Assignment
        Statistical analysis of dataset


Learning Objectives
    Understand Mean, Median
    Understand Variance and Standard Deviation
    Perform statistical calculations using Python and Numpy
    Analyze dataset using statistical measures
    Understand importance of statistics in Data Science & ML

    So far, we have:

    • Loaded data
    • Cleaned data
    • Visualized data
    • Performed EDA

    Now comes the most important foundation of Data Science: Statistics 

    It helps us:
        Understand data
        Summarize data
        Make decisions
           
    Before building Machine Learning models, we must understand:

    • How data is distributed
        Assume one class 50 students
            and average percentage is 70

            distributed data meaning, 
            
            Good dataset is: all students marks is close to average value
                             STD is low

            Bad dataset: if student scored marks 10, i.e. very far from average value
                         we have outliers meaning we have extreme high and extreme low.



    • What is the average
    • How much variation exists

    use statistics to make data-driven decisions.


1. Mean (Average)
    “Mean is the average value of data.”

    Formula:

        Mean = Sum of values / Total values
        Example
        Data = [10, 20, 30]

        Mean = (10 + 20 + 30) / 3 = 20

2. Median
    “Median is the middle value after sorting data.”

    Example
        Data = [10, 20, 30] → Median = 20

        Even case:
            Data = [10, 20, 30, 40]
            Median = (20 + 30) / 2 = 25


3. Variance
    “Variance measures how far data is spread from the mean.”
        High Variance = data widely spread
        Low Variance = data close to mean

4. Standard Deviation
    “Standard deviation is the square root of variance.”
    It tells how much data deviates from the average

    STD LOW is GOOD



Hands-On Practical
    Now we will calculate statistics using Python.

    Step 1 - Create File
        statistics_demo.py

    P 1 - Using Python
        data = [10, 20, 30, 40, 50]
        mean = sum(data) / len(data)

        print("Mean:", mean)

    P 2 – Using NumPy
        import numpy as np

        data = [10, 20, 30, 40, 50]

        data = np.array(data)

        print("Mean:", np.mean(data))
        print("Median:", np.median(data))
        print("Variance:", np.var(data))
        print("Standard Deviation:", np.std(data))


        (venv) PS C:\vat\SW\CO\DS-GA\Notes\Phase-2\Day18-Statistics\prj> python .\handson.py   
        Mean: 30.0
        Median: 30.0
        Variance: 200.0
        Standard Deviation: 14.142135623730951

    if we change all data points close to mean value:
        Note: install numpy library -  pip install numpy

        import numpy as np

        data = [31, 32, 30, 33, 34]

        data = np.array(data)

        print("Mean:", np.mean(data))
        print("Median:", np.median(data))
        print("Variance:", np.var(data))
        print("Standard Deviation:", np.std(data))

        (venv) PS C:\vat\SW\CO\DS-GA\Notes\Phase-2\Day18-Statistics\prj> python .\handson.py   
        Mean: 32.0
        Median: 32.0
        Variance: 2.0
        Standard Deviation: 1.4142135623730951


    P 3 – Using Pandas (Dataset) -  2D ( rows and columns )
        Note: install pandas library -  pip install pandas

        import pandas as pd

        df = pd.read_csv("students.csv")

        print("Average Marks:", df["Marks"].mean())
        print("Median Marks:", df["Marks"].median())
        print("Max Marks:", df["Marks"].max())
        print("Min Marks:", df["Marks"].min())

    P 4 – Visualization Insight
        Note: pip install matplotlib seaborn

        import seaborn as sns
        import matplotlib.pyplot as plt

        sns.histplot(df["Marks"])

        plt.title("Marks Distribution")
        plt.show()        

        This shows how marks are distributed


is data symmetric or skewed ?
are there outliers ?
is mean equal to median ?        

Real-World Use of Statistics

    Statistics is used in:
        • Machine Learning models
        • Business analytics
        • Risk analysis
        • Recommendation systems

    Use statistics to Analyze user behavior and trends

Session Summary
    Today we learned:
        Mean and Median
        Variance
        Standard Deviation
        How to calculate using Python
        How to analyze dataset statistically

    Statistics is the foundation of Machine Learning.