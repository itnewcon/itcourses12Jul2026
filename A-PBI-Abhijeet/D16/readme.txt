Day 16 - introduction to DAX
we have learned:
    Data Import
    Data Cleaning
    Power Query
    Relationships
    Calendar Tables
    Hierarchies
    Model Optimization

DAX is the formula language of Power BI.

Think of DAX as:
    Excel formulas for Power BI
    SQL calculations inside reports
    Business logic engine for analytics

    Almost every professional Power BI dashboard uses DAX.

What is DAX?
Measures vs Calculated Columns
Creating your first Measure


Learning Objectives
    Understand DAX fundamentals
    Explain Measures and Calculated Columns
    Create your first DAX Measure
    Use measures inside visuals
    Understand aggregation functions

DAX stands for:
    Data Analysis Expressions
    It is the formula language used in Power BI.

Why Do We Need DAX?
    Imagine management asks:
        Total Sales
        Total Profit
        Average Sales
        Sales Growth
        Top Products    

    These calculations are created using DAX

    Sales Table:
        Product	Sales
        Laptop	45000
        Mobile	30000
        Tablet	25000        

    What is Total Sales ?
    Instead of calculating manually every time, we create a DAX measure.        
    DAX helps Power BI calculate business metrics dynamically.



    
Hands-On 2: Set Default Summarization
    Suppose you drag Sales
    PowerBI automatically does:
        Sum of Sales

        Sometimes we want different behavior

    Go to: Data View
    Select Column: Sales
    Go to:  Column Tools
    Find: Summarization Dropdown menu
        Sum
        Average
        Count
        Do Not Summarize
        Minimum
        Maximum

    Select: Sales
    Set: Sum

    Select: CustomerName
    Set: Do Not Summarize    

    Default summarization improves user experience.


Measures vs Calculated Columns
    Calculated column
        Creates a new column: Sales
        New Column: Tax (10% on the sales)
        Tax = Sales(SalesAmount) * 0.18

    Characteristics:
        Stored in model
        Calculated row by row
        Increase model size

Measure:
    It performs calculations dynamically
        Total sales = SUM(Sales[SalesAmount])

        PowerBI calculates only when needed

        Characteristics
            Dynamic
            Fast
            Does not create new column
            Preferred for reporting
        
        Stored in Model     Yes     No
        Uses memory         More    Less
        Row-by-row          Yes     No
        aggregation         limited excellent
        reporting           less used   most used


        Whenever possible, use Measures intead of calculated columns

Create Dataset
    Product,Region,SalesAmount
    Laptop,West,45000
    Mobile,East,30000
    Tablet,South,25000
    Chair,North,12000
    Bed,West,50000
    Sofa,East,35000
    Notebook,South,5000
    Pen,North,2000        

    salesdata.xlsx

Import Dataset into Power BI
    Home → Get Data → Excel Workbook
    Select: SalesData.xlsx
    Click: Load

Verify Table Name
    Look at Fields Pane
        Sales

    Always verify table name before writing DAX


HANDS-ON 1: Create First Measure
    Calculate: Total sales

    Create Measure:
        Click: Modeling -> New Measure
        Formula Bar
            Enter: Total Sales = SUM(Sales[SalesAmount])
        
    PBI Created:
        Total Sales
        with calculator icon

        Calculator icon means: Measure
