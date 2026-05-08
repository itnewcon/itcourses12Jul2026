Data Profiling
    we learned how to import data into Power BI.
    we’ll learn something extremely important in real-world analytics projects


Data Profiling

Before building reports or dashboards,  we must first understand the quality of our data.

Note: Bad data leads to bad decisions

Today we will learn how to inspect data, identify issues, detect null values, and ensure
our dataset is clean and ready for analysis.

Learning Objectives
    Understand columns and data structure
    Identify different data types
    Understand column quality
    Analyze column distribution
    Detect null values
    Identify data quality issues
    Change incorrect data types

Unserstanding Columns
    Columns represent attributes or fields in a dataset   

     Example from Our Dataset
        Column	        Meaning
        OrderDate	    Date of order
        Region	        Sales region
        Category	    Product category
        Product	        Product name
        Sales	        Revenue amount
        Profit	        Profit earned
        Quantity	    Units sold

    Every column tells a story about the business.

Data Types                  
    Each column must have the correct data type


    Common Data Types
        Data Type	Example
        Text	    Region
        Number	    Sales
        Date	    OrderDate
        Decimal	    Profit Margin


    Why Data Types Matter
        Wrong data types can cause:
            Incorrect calculations
            Broken charts
            Sorting problems


        Example
            If Sales is stored as Text:
                SUM will fail
                Charts may not work correctly

    Column Quality
        Column Quality helps identify:
            Valid values
            Errors
            Empty values

    Quality Indicators
        Indicator	Meaning
        Valid	    Correct data
        Error	    Problematic value
        Empty	    Null or blank


    PBI visually shows data health using profiling tools

Column distribution
    Column Distribution shows:
        Unique values
        Duplicate values
        Frequency of data        

    Example:
        Region column:
            West
            East
            South
            North

        This helps understand business distribution.

Hands-On

    Dataset We Are Using
        OrderDate,Region,Category,Product,Sales,Profit,Quantity
        2024-01-05,West,Furniture,Chair,12000,2000,5
        2024-01-10,East,Technology,Laptop,45000,8000,3
        2024-01-12,South,Office Supplies,Pen,2000,500,20
        2024-02-01,North,Furniture,Table,15000,3000,2
        2024-02-05,West,Technology,Mobile,30000,6000,4
        2024-02-10,East,Office Supplies,Notebook,5000,1200,10
        2024-03-01,South,Furniture,Sofa,40000,9000,1
        2024-03-05,North,Technology,Tablet,25000,5000,3
        2024-03-10,West,Office Supplies,Marker,3000,700,15
        2024-03-15,East,Furniture,Bed,50000,10000,2

STEP 1: Open Existing Power BI File
    Activity
        Open:    Day3_ImportDemo.pbix

    Today we will inspect the data we imported yesterday.

STEP 2: Open Power Query Editor
    Steps
        Click:   Home → Transform Data    

    This opens Power Query Editor, where data cleaning and profiling happen

STEP 3: Explore Dataset
    Activity
        You should observe:
            Rows
            Columns
            Headers
            Data values

    Always spend time understanding the dataset before analysis

STEP 4: Enable Data Profiling Tools
    Steps
        Go to:
            View Tab

        Enable:
            Column Quality
            Column Distribution
            Column Profile    

    These tools help us understand data health visually


STEP 5: Understand Column Quality
    Activity
    Click:
        Region Column

    Observe:
        Valid percentage
        Empty values
        Error values

    All values should show:
        100% Valid

STEP 6: Understand Column Distribution
    Activity
        Click:
            Category Column

    Observe:
        Unique values
        Duplicate values
    
    Expected Categories
        Furniture
        Technology
        Office Supplies

    This helps identify repeated business categories.        