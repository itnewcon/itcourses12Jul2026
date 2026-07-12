Working with Dates

Example:
    Monthly sales
    Quarterly profit
    Yearly growth
    Daily transactions

In PBI, date analysis helps businesses understand trends over time

Today we will learn:
    Date hierachies
    Date functions
    Extracting date information
    Calculating order age

Learning Objectives
    Understand date hierarchies
    Used date functions
    Create year, Quarter, and month columns
    extract weekday names
    caluclate age of orders

1. date hierachies
When Power BI detects a date column, it automatically creates a hierarchy.
    From:
    OrderDate

    Power BI automatically creates:

        Year
        Quarter
        Month
        Day

    2024
    └── Q1
        └── January
            └── 5

Date hierarchies make reports interactive and powerful


2. Date Functions
   Date functions help extract useful business information from dates.

   Common Date Functions
    Function	Example Output
    Year	    2024
    Month	    January
    Quarter	    Q1
    Day	        Monday
    Weekday	    Friday 

    Usage:

    Yearly sales	        Year
    Quarterly growth	    Quarter
    Monthly trend	        Month
    Weekend analysis	    Weekday

    Most dashboards heavily depend on date-based analysis



STEP 1: Create Dataset in Excel
    Open Excel
    Create columns:
        | OrderID | CustomerName | OrderDate | Region | Sales |

    OrderID,CustomerName,OrderDate,Region,Sales
    1001,Amit Sharma,2024-01-05,West,12000
    1002,Priya Singh,2024-02-10,East,15000
    1003,Rahul Verma,2024-03-15,South,18000
    1004,Sneha Iyer,2024-04-20,North,22000
    1005,Arjun Patel,2024-05-12,West,25000
    1006,Neha Joshi,2024-06-25,East,28000
    1007,Rohan Gupta,2024-07-08,South,32000
    1008,Kavya Nair,2024-08-18,North,36000

Step 2: Save
    DatePracticeData.xlsx

STEP 3: Open Power BI
    Blank Report

STEP 4: Import Excel Dataset
    Home -> Get Data -> Excel Workbook
    Select: DatePracticeData.xlsx

    Select Sheet1
    Click: Load

STEP 5: Verify Date Type
    Go to: Data View
    Check: OrderDate
    shows Date Type  

    OR

    Select Column
    Go to: Column Tools -> Data Type -> Date

    Correct date type is mandatory for date functions.

Step 6 - Open Power Query
    Click: Home -> Transform Data

    1: Crate Year Column
        Goal: Extract 2024 from : 2024-01-05

        Select: OrderDate column
        Go to: Add column -> Date -> Year -> Year

        New column: Year

    2: Create Quarter Column
        Select: OrderDate Column
        Goto: Add Column -> Date -> Quarter -> Quarter of Year

    3: Create Month Column
        Steps
            Select:
                OrderDate Column
            Go to:
                Add Column → Date → Month → Name Of Month
                Expected Result

            Values like:

                January
                February
                March
                    
    4: Extract Weekday
        Goal
            Find:
                Friday

            From:
                2024-01-05

            Steps
                Select:
                    OrderDate Column
                Go to:
                    Add Column → Date → Day → Name Of Day
                    Expected Result

                Values like:
                    Monday
                    Tuesday
                    Friday


    5. Calculate Age of Orders
        Goal
            Find how many days old each order is.

        Steps
        Select: OrderDate Column
        Go to: Add Column → Date → Age
        Expected Result
            Values showing:
                Days
                Hours
                Minutes

