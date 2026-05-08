Project
The company has sales data and wants to underestand
    Customer purchase trends
    Which products sell the most
    which region generates highest revenue


Your task is to analyze the data and create insights using the tools we learned in this course.

Learning Objectives
    Perform complete data analysis workflow
    Clean and analyze dataset
    Use Python for analysis
    Extract business insights

Dataset

Create dataset:

retail_sales.csv

OrderID,Product,Category,Region,Sales,Quantity,Profit
1001,Laptop,Electronics,North,50000,1,8000
1002,Mobile,Electronics,South,20000,2,5000
1003,Chair,Furniture,West,7000,3,2000
1004,Table,Furniture,East,10000,2,3000
1005,Headphones,Electronics,North,3000,5,1000
1006,Sofa,Furniture,South,25000,1,6000
1007,Keyboard,Electronics,West,2000,4,800
1008,Monitor,Electronics,East,15000,2,3500
1009,Laptop,Electronics,South,52000,1,9000
1010,Chair,Furniture,North,6500,2,1800 

Business Questions
    Which category generates highest sales?
    Which region generates most revenue?
    Which product is most profitable?
    What is the total sales?
    What is the average profit?


Step 2 – Python Data Analysis

    Load dataset.

    import pandas as pd
    df = pd.read_csv("retail_sales.csv")
    print(df.head())

Total Sales
    total_sales = df["Sales"].sum()

    print("Total Sales:", total_sales)

Category Sales
    category_sales = df.groupby("Category")["Sales"].sum()
    print(category_sales)    

Region Sales
    region_sales = df.groupby("Region")["Sales"].sum()
    print(region_sales)    

Most Profitable Product
    top_profit = df.sort_values(by="Profit", ascending=False)
    print(top_profit.head())    

Step 3 – Visualization (Python)
    import matplotlib.pyplot as plt
    category_sales.plot(kind="bar")
    plt.title("Sales by Category")
    plt.show()



Power BI Dashboard
    Total Sales
    Sales by Region
    Sales by Category
    Profit by Product
    Quantity sold

Chart	       Use
Bar chart	Sales by category
Pie chart	Sales by region
Card	    Total sales
Table	    Product performance    

Dashboard Layout

    Dashboard should contain:
        KPI Cards
            Total Sales
            Total Profit
            Total Quantity
        Charts
            Sales by Category
            Sales by Region
        Product Performance Table

    Business insights : must write 3–5 insights.

Criteria	            Marks
Data Analysis	        25
Python Implementation	25
Dashboard Design	    25
Insights Quality	    25

Total = 100 marks    

Over the past sessions, we learned the complete journey of Data Analytics.

You learned how to:
    Analyze data using Excel
    Query data using SQL
    Process data using Python
    Build dashboards using Power BI
    Apply statistics and predictive analytics

    These are the exact skills companies expect from Data Analysts.