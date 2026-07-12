Basic DAX Functions

Today we will learn:
    SUM
    AVERAGE
    COUNT
    DISTINCTCOUNT

Learning Objectives
    Understand aggregation functions
    Create multiple DAX measures
    Display KPIs using Cards
    Use measures in charts and tables
    Understand the difference between COUNT and DISTINCTCOUNT

What is Aggregation?

    Aggregation means:

        Combining multiple values
        into a single result

    Examples:
        Total Sales
        Average Profit
        Number of Orders
        Number of Customers

1. SUM()
    Adds all numeric values
        SUM = 

    What is total company sales ?

    SUM is the most commonly used DAX Function

2. AVERAGE()
    Purpose
        Calculates average value.
            AVERAGE=

    Business Eample:
        What is average order value?

    It helps Understand typical performance

3. COUNT()
   Counts rows containing values
    COUNT =

   How many orders do we have?

4. DISTINCTCOUNT()
    Counts unique values

    COUNT = 4

    DISTINCTCOUNT = 3        

    How many unique customers purchased?



STEP 1: Create Dataset

    Open Excel.

    Create:

        OrderID	Product	Region	SalesAmount

    Copy Dataset

        OrderID,Product,Region,SalesAmount
            1001,Laptop,West,45000
            1002,Mobile,East,30000
            1003,Tablet,South,25000
            1004,Chair,North,12000
            1005,Bed,West,50000
            1006,Sofa,East,35000
            1007,Notebook,South,5000
            1008,Pen,North,2000
            1009,Laptop,West,42000
            1010,Mobile,East,28000

STEP 2: Save File
    Save as:
        SalesData.xlsx

STEP 3: Import Dataset
    Open Power BI.

    Go to:
        Home → Get Data → Excel Workbook

    Select:
        SalesData.xlsx

    Click:
        Load


STEP 4: Verify Table Name
    Suppose Power BI imported table as:
        Sales

    If your table name differs, use your actual table name.


HANDS-ON 1: Create Total Sales Measure
    Step 1
        Go to:
        Modeling → New Measure
    Step 2
        Enter Formula
        Total Sales=SUM(Sales[SalesAmount])

    Step 3
    Press Enter
    Verify
        Create Card Visual.

        Drag:
            Total Sales

        onto card.

    Expected Result
        274000



