EDA - Exploratory DA
    Statistics + Visualization + Insight Extraction

Learning Objectives
    Before building dashboards or prediction models, 
    we must understand the data deeply.
    This process is called EDA


    EDA helps us:
        understand structure of data
        Identify patterns
        Detect Outliers
        Discover relationships
        Generate business insights    

    Good EDA = Strong Analysis
    Poor EDA = Wrong Conclusions

    Understand Dataset Structure
    Generate descriptive statistics
    Identify missing values
    Detect outliers
    Identify trends and relationships
    Extract business insights

S1-Create file-sales.csv
    OrderID,Region,Product,Sales,Quantity,Discount
    1001,North,Laptop,50000,2,5
    1002,South,Mobile,20000,5,10
    1003,East,Laptop,55000,1,5
    1004,West,Tablet,15000,3,15
    1005,North,Mobile,25000,4,10
    1006,South,Laptop,60000,2,5
    1007,East,Tablet,18000,2,12
    1008,West,Mobile,22000,3,10
    1009,North,Laptop,52000,2,5
    1010,South,Tablet,17000,3,15

S2-Load Dataset
    import pandas as pd
    import matplotlib.pyplot as plt

    df = pd.read_csv("sales.csv")

S3-Basic Understanding
    View First Rows
        df.head()

    Dataset Info - data types, null values
        df.info()

    Summary Statistics - mean, min, max, std
        df.describe()

S4-Univariate Analysis
    plt.hist(df["Sales"])
    plt.title("Sales Distribution")
    plt.xlabel("Sales")
    plt.ylabel("Frequency")
    plt.show()

    are sales values are evenly distributed ?
    any extreme values ?

    Box Plot (Outlier Detections)
        plt.boxplot(df["Sales"])
        plt.title("Sales Boxplot")
        plt.show()

        points outside box = Possible outliers

S5 - Bivariate Analysis
    Sales by Region
        region_sales = df.groupby("Region")["Sales"].sum()
        region_sales.plot(kind="bar")
        plt.title("Region Wise Sales")
        plt.show()

        Which region performs best ?

    Sales vs Discount
        plt.scatter(df["Discount"], df["Sales"])
        plt.title("Discount vs Sales")
        plt.xlabel("Discount")
        plt.ylabel("Sales")
        plt.show()

        Does higher discount increase sales ?

S6 - Multivariate Analysis
    Region + Product
        df.groupby(["Region","Product"])["Sales"].sum()

    This shows deeper relationship between multiple categories

S7 - Extract business insights
    North region generates higest revenue
    Laptop has highest total sales
    High discounts do not always mean high sales
    Sales values vary moderately 

EDA answer these:
    Which region growing?
    Which product profitable?
    Is discount strategy working?