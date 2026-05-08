Statistics for DA
    Mean, Median, Mode

Till now we analyzed data using pandas and created charts
But to truly understand data, we must understand Statistics
Today we learn the 3 most important statistical concepts

Mean
Median
Mode

These help us understand:
    Average performance
    Central value
    Most frequent value

Statistics helps us make data-driven decisions

Learning objectives
    understand mean
    understand Median
    understand Mode
    calculate manually
    calculate using python
    interpret results


1 Mean (Average)
    mean = (sum of all values) / number of values

    Example:
        Sales values:
            10, 20, 30, 40, 50

            Mean = (10+20+30+40+50) / 5 = 30

        Python Code:
            import pandas as pd
            data = [10, 20, 30, 40, 50]
            df = pd.Series(data)
            print("Mean:",df.mean())

2 Median (Middle Value)
    Median = Middle number after sorting.
    Example:
        10, 20, 30, 40, 1000 

        Mean = 220
        Median = 30

    Median is not affected by extreme values (outliers)

        print("Median:",df.median())

3 Mode (Most Frequent Value)

    Mode = Value that appears most often.

    Example:
        10, 20, 20, 30, 40

        Mode = 20

        print("Mode:", df.mode())


    You analyze employee salaries:

    [25000, 26000, 27000, 28000, 500000]

    Mean → Very High
    Median → Realistic

    That is why Median is important in salary analysis.



Practical Dataset

    Use this sample dataset:

    Student,Marks
    Amit,80
    Neha,75
    Ravi,90
    Sneha,85
    Arjun,70
    Karan,75
    Priya,95

    Save as: marks.csv

    Load Dataset
        df = pd.read_csv("marks.csv")

        print("Mean:", df["Marks"].mean())
        print("Median:", df["Marks"].median())
        print("Mode:", df["Marks"].mode())



import pandas as pd

df = pd.read_csv("marks.csv")

mean_value = df["Marks"].mean()
median_value = df["Marks"].median()
mode_value = df["Marks"].mode()[0]

print("Mean:", mean_value)
print("Median:", median_value)
print("Mode:", mode_value)


















