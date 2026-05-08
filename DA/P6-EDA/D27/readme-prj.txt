Today we are not learning a new concept.
Today we are acting like Data Analysts in a company.
A Sales Manager has given us raw sales data.

Our job:
    Clean the data
    Analyze performance
    Create charts
    Provide business insights
    This is exactly how real projects work.


You work in a retail company.

Manager asks:
    What is Total Revenue ?
    Which region performs best ?
    Which product sells most ?
    Is discount affecting sales ?
    Give 5 business insights 

Step 1: Create Dataset
    sales.csv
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
    1011,East,Mobile,24000,4,8
    1012,West,Laptop,58000,2,5

Step 2: Import Libraries
    import pandas as pd
    import matplotlib.pyplot as plt

Step 3: Load and Check Data
    df = pd.read_csv("sales.csv")

    print(df.head())
    print(df.info())
    print(df.describe())

Step 4: Data Analysis    
    Total Sales
        total_sales = df["Sales"].sum()
        print("Total Sales:", total_sales)

    Region-wise Sales
        region_sales = df.groupby("Region")["Sales"].sum()
        print(region_sales)

    Product-wise Sales
            ??

    Best Region
        print("Best Region:", region_sales.idxmax())

    Best Product
        ??

Step 5 - Create Visualizations
    Bar Chart – Region Sales
    Pie Chart – Product Share
    Scatter Plot – Discount vs Sale

Step 6 – Extract Business Insights



