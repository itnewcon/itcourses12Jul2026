Data Cleaning

Part 1 - Learning Objectives
    Understand data cleaning and why it is important
    Identify and handle missing values
    Use drop() and fillna() methods
    Detect and remove duplicate data
    Clean real-world datasets using Pandas

    In the previous session, we learned how to load and analyze data using pandas

    But data is not clean,
    You will often see:
        Missing values
        Duplicate records
        Incorrect data

    If we directly use such data in ML, results will be wrong.
    
    So before analysis, we must clean data.
    This process is called Data Cleaning or Data Preprocessing.

    This is one of the most important steps in DS

What are Missing Values ?
    Missing values are data points that are empty or not available

    Name	Marks
    Rahul	85
    Amit	NaN
    Sneha	78

    NaN means Not a Number, which indicates missing data.

Detect Missing Values
    df.isnull()

to count missing values
    df.isnull().sum()


Drop Missing Values
    Sometimes we remove rows with missing values.
        df.dropna()

        This removes rows where any value is missing.

    Fill Missing Values
        Instead of removing data, we can fill it.
            df.fillna(0)

        Example:
            df.fillna( df["Marks"].mean() )

            We replace missing values with average or default values

    Duplicates        
        Duplicate data, means repeated rows.
            Name	Marks
            Rahul	85
            Rahul	85

        Detect Duplicates
            df.duplicated()

        Drop Duplicates
            df.drop_duplicates()

Hands-On Practical
    Now we will clean a messy dataset step by step

    messy_data.csv        
        Name,Marks,Age
        Rahul,85,20
        Amit,,21
        Sneha,78,
        Rahul,85,20
        Riya,90,19

    Create Python File
        data_cleaning.py

        1. Load Data        
            import pandas as pd
            df = pd.read_csv("messy_data.csv")
            print(df.head(3))
        
        2. Check MIssing Values
            print( df.isnull() )
            print( df.isnull().sum())

        3. Fill Missing Values
            df["Marks"].fillna( df["Marks"].mean(), inplace=True )
            df["Age"].fillna( df["Age"].mean(), inplace=True )

            print(df)

        4. Remove Duplicates
            df = df.drop_duplicates()
            print(df)

        5. Save Clean Data
            df.to_csv("clean_data.csv",index=False)

        This saves cleaned data into a new file.

    Data cleaning is used in:
        • Machine learning preprocessing
        • Business analytics
        • Financial data processing
        • Healthcare systems


Assignment:
    Take any dataset (CSV)
        Examples:
            • Student data
            • Sales data
            • Employee data

    Perform Cleaning
        Identify missing values
        Fill or remove missing values
        Remove duplicates

    Save Clean Data
        df.to_csv("cleaned_dataset.csv",index=False)

    Additional Tasks:
        Replace missing values with median
        Sort dataset
        Remove rows with too many missing values


Summary:
    Today we learned:
        What is Data Cleaning
        Handle missing values
        dropna() and fillna()
        Removing duplicates
        Cleaning real-world dataset

Data cleaning is one of the most critical steps in Data Science because clean data leads to accurate results.    