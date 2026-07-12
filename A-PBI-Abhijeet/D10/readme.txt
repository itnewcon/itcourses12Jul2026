Advanced Power Query
    So far we have learned:
        Data Cleaning
        Transformations
        Date Operations
        Merge and Append Queries

Today, we’ll move into advanced Power Query operations that are heavily 
used in real-world projects.

We will learn:
    Conditional Columns
    Index Columns
    Group By operations

    These features help us create business logic and summarized datasets without coding.

Learning Objectives
    By the end of this session, you will be able to:
        Create Conditional columns
        Add index columns
        perform group by aggregation
        create customer segments
        add row numbers
        aggregate sales by region

Conditional Columns
    Conditional columns work like IF-ELSE conditions

    if Sales > 30000:
        High Value
    Else:
        Regular


Usage:
    Scenario	                Example
    Customer Segmentation	    Premium vs Regular
    Risk Classification	        High vs Low
    Sales Categories	        Good / Average / Poor    


    Conditional columns help automate business logic.

2. Index Columns
    Index Columns create sequential row numbers.
        Index	Customer
        1	    Amit
        2	    Priya
        3	    Rahul
    Index columns are commonly used in ETL workflows.

3. Group By
    Group By summarizes data
        Before:
            Region	Sales
            West	10000
            West	20000

        After Group By:
            Region	Total Sales
            West	30000


    Common Aggregations
        Aggregation	    Meaning
        Sum	            Total
        Count	        Number of rows
        Average	        Mean
        Min	            Smallest value
        Max	            Largest value

    Group By is one of the most powerful data summarization tools

STEP 1: Create Dataset in Excel
    Open Excel
        Create columns:
            | CustomerID | CustomerName | Region | Sales |

        Copy This Dataset
            CustomerID,CustomerName,Region,Sales
            C001,Amit Sharma,West,12000
            C002,Priya Singh,East,45000
            C003,Rahul Verma,South,18000
            C004,Sneha Iyer,North,52000
            C005,Arjun Patel,West,25000
            C006,Neha Joshi,East,30000
            C007,Rohan Gupta,South,60000
            C008,Kavya Nair,North,15000

PBI -> Blank Report
    Import Dataset
        Home → Get Data → Excel Workbook
        Select:
            AdvancedPowerQueryData.xlsx
            Select Sheet1
        Click:
            Load

STEP 5: Open Power Query
    Steps
        Click:
            Home → Transform Data



HANDS-ON 1: Create Conditional Column
    Goal
    Create:
        Customer Segment

    Rules:
        Sales > 30000 → Premium
        Otherwise → Regular
    Steps
        Go to:
            Add Column → Conditional Column

        Configure
            New Column Name
                CustomerSegment    

        Condition
            Field	Operator	        Value
            Sales	is greater than	    30000
        Output
            True:
                Premium

            False:
                Regular
            Click OK                

    Expected Result
        Sales	CustomerSegment
        45000	Premium
        12000	Regular            

    This is similar to IF conditions in Excel




HANDS-ON 3: Group By Region
Goal
    Calculate total sales by region.

Steps
    Select:
        Region Column
    Go to:
        Home → Group By
    Configure
        Group By
            Region
        New Column Name
            TotalSales
        Operation
            Sum
        Column
            Sales
        
    Click OK

    Expected Result
        Region	TotalSales
        West	37000
        East	75000
        South	78000
        North	67000