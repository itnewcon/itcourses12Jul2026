Data Visualization

We cleaned and analyzed data, but managers dont like reading numbers
they don't understand numbers

Today we learn Data Visualization using Matplotlib

Charts help us:
    Identify trends
    Compare regions
    Detect patterns
    Present insights clearly

    A good analyst doesn’t just analyze data — they present it clearly

Learning Objectives
    Import matplotlib
    Create line chart
    Create bar chart
    Create pie chart
    Add title and labels
    Interpret visual insights


What is Matplotlib?
    Matplotlib is a Python library used for creating charts and graphs.

    It works well with Pandas.

    Create a prj directory
    Change to prj directory
    Install VENV
    Activate VENV
    Install Library
        $ pip install matplotlib pandas

    Dataset - sales.csv
    OrderID,Region,Product,Sales,Quantity
    1001,North,Laptop,50000,2
    1002,South,Mobile,20000,5
    1003,East,Laptop,55000,1
    1004,West,Tablet,15000,3
    1005,North,Mobile,25000,4
    1006,South,Laptop,60000,2
    1007,East,Tablet,18000,2
    1008,West,Mobile,22000,3


    Import Libraries
        import pandas as pd
        ipmort matplotlib.pyplot as plt
        
    Load it:
        df = pd.read_csv("sales.csv")
        print(df)

    Line Chart
        Used for:

            Sales trend over time
            Growth patterns

            Example: Sales per Order
                # plt.plot(X, y)
                plt.plot(df["OrderID"], df["Sales"])
                plt.title("Sales Trend")
                plt.xlabel("Order ID")
                plt.ylabel("Sales")
                plt.show()

        Line chart shows change over time or sequence.

    Bar Chart
        Used for:
            Comparing Categories
            Region-wise sales

        first group data:
            region_sales = df.groupby("Region")["Sales].sum()

        Now create chart:
            region_sales.plot(kind=bar)
            plt.title("Region Wise Sales")
            plt.xlabel("Region")
            plt.ylabel("Total Sales")
            plt.show()

        Bar chart = Comparison tool.            

    Pie Chart - Percentage Distribution
        Market Share
        Percentage Contribution

        region_sales.plot(kind="pie", autopct=%1.1f%%)
        plt.title("Sales Distribution by Region")
        plt.ylabel("")
        plt.show()

        Pie chart shows proportion.


    Histogram (Distribution)
        plt.hist(df["Sales"])
        plt.title("Sales Distribution")
        plt.xlabel("Sales")
        plt.ylabel("Frequency")
        plt.show()

        Shows how sales values are distributed


Manager asks:

    “Which region performs best?”
    “Show sales visually.”
    “Which product contributes most?”    

Assignment – Create Sales Charts
    Load Dataset
    Create
        Region-wise bar chart
        Product-wise pie chart
        Sales trend line chart
        Add title and labels
        Interpret findings
