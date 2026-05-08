Mini Data Analysis Project

Superstore Data Analysis

Learning Objectives:
    1. Perform end-to-end data analysis
    2. Apply:
        Pandas
        Data Cleaning
        Visualization
        EDA

    3. Generate business insights from data
    4. Understand how data is used in real companies
    5. Build a portfolio Project


    Till now, we have learned:

    • NumPy
    • Pandas
    • Data Cleaning
    • Visualization
    • EDA

    Now it’s time to combine everything into a real-world project.

    Today’s project is: Superstore DA

    This dataset represents sales data of a retail company.

    data analysts analyze such data to answer questions like:
        • Which products sell the most?
        • Which region generates highest profit?
        • Where are losses happening?

        So today, you will act as a Data Analyst.

Project Overview:
    We will analyze a retail dataset and answer business questions.

    Dataset Columns:
        Order ID
        Product
        Category
        Region
        Sales
        Profit
        Quantity

    

Practical (VSCode)
Open VSCode

    Step 1 – Load Dataset
        import pandas as pd

        df = pd.read_csv("superstore.csv")

        print(df.head())

    Step 2 – Basic Analysis
        print(df.info())
        print(df.describe())

        Explain:
            “This helps us understand the dataset structure.”        

    Step 3 – Data Cleaning
        print(df.isnull().sum())

        df = df.dropna()
        df = df.drop_duplicates()

    Step 4 – Total Sales & Profit
        print("Total Sales:", df["Sales"].sum())
        print("Total Profit:", df["Profit"].sum())
    
    Step 5 – Sales by Category
        print(df.groupby("Category")["Sales"].sum())

    Step 6 – Profit by Region
        print(df.groupby("Region")["Profit"].sum())

    Step 7 – Visualization
        Bar Chart
            import matplotlib.pyplot as plt

            df.groupby("Category")["Sales"].sum().plot(kind="bar")

            plt.title("Sales by Category")
            plt.show()
        Heatmap
            import seaborn as sns

            sns.heatmap(df.corr(), annot=True)
            plt.show()

        Scatter Plot
            plt.scatter(df["Sales"], df["Profit"])
            plt.xlabel("Sales")
            plt.ylabel("Profit")
            plt.show()

    Step 8 - Insights
        Which category has highest sales?
        Which region has highest profit ?
        are there any losses?
        Is higher sales always giving higher profit?

    
    This is exactly what Data Analysts do in companies like:
    They analyze data and present insights to management for decision-making.”
    