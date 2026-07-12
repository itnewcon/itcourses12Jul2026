Calendar Table

In the previous sessions, we learned:
    Relationships
    Data Modeling
    Cross-filtering

most imp concepts in PBI : Calendar Table (Date Table)

Almost every professional Power BI project uses a Calendar Table.
Why?

Because business reporting depends heavily on:
    Yearly analysis
    Monthly trends
    Quarterly reports
    Time intelligence calculations

Without a proper Date Table:
    Time calculations may fail
    Relationships become weak
    DAX functions may not work properly    

Today we’ll understand:
    Why Date Tables matter
    Time Intelligence foundation
    Creating Date Table using DAX
    Marking as Date Table"

Learning Objectives
    Understand Calendar Tables
    Explain why Date Tables are important
    Create Date Table using DAX
    Mark a table as Date Table
    Build foundation for Time Intelligence

Why Date Tables Matter
    A Date Table is a dedicated table containing all dates for analysis

    Example
        Date
        01-Jan-2024
        02-Jan-2024
        03-Jan-2024

Why Important?
    Power BI uses Date Tables for:

        Time Intelligence
        Year-to-Date calculations
        Monthly analysis
        Quarterly reports
        Date filtering    

Without Date Table
    Problems may occur:
        Missing months
        Incorrect calculations
        Broken time analysis        

Time Intelligence Foundation
    Time Intelligence means analyzing data over time
    Examples
        Analysis Type	    Example
        Monthly Sales	    Jan vs Feb
        Quarterly Profit	Q1 vs Q2
        Yearly Growth	    2024 vs 2025
        Running Total	    Cumulative sales        


Common DAX Time Functions
    Function	        Purpose
    TOTALYTD	        Year-to-date
    SAMEPERIODLASTYEAR	Previous year comparison
    DATEADD	            Add/subtract dates
    DATESMTD	        Month-to-date

    Time Intelligence is impossible without proper Date Tables.



Hands-On Practical
    Create Sales Dataset in Excel
        | OrderID | OrderDate | Product | Sales |

        OrderID,OrderDate,Product,Sales
        1001,2024-01-05,Laptop,45000
        1002,2024-02-10,Mobile,30000
        1003,2024-03-15,Tablet,25000
        1004,2024-04-20,Chair,12000
        1005,2024-05-12,Bed,50000
        1006,2024-06-25,Sofa,35000
        1007,2025-01-08,Laptop,48000
        1008,2025-03-18,Mobile,42000

    Save as:
        SalesData.xlsx

    Open Power BI
        Blank Report
        Import Dataset
            Home GetData ExcelWorkbook
            Select: SalesData.xlsx
            Select Sheet1
            Click: Load
        
        Verify OrderDate Data Type
            Go to: Data View
            Check: OrderDate
            Mustbe: Date Type
            If not date:
                Select column -> Goto: Column Tools -> data type -> Date

        Create Calendar Table Using DAX
            Data Analysis Expressions: it is the formula language of PowerBI

            Go to: Modeling Tab
            Click: New Table

            formula bar appears:
                Enter: Calendar=CALENDAR(DATE(2024,1,1),DATE(2026,12,31))

                press enter key

                New Table created: Calendar

            Rename Date Column
                Inside Calendar table:
                    Column name may appear as:
                        Date
                            Keep it as: Date
            
            Create Additional Date Columns
                Create: Year, mOnth, Quarter

            Create Year Column
                Select: Calendar Table
                Click: New Column
                    Year = YEAR(Calendar[Date])

            Create Month Column
                Click New Column
                formula: Month=FORMAT(Calendar[Date],"MMMM")
            Create Quarter Column
                formula: Quarter = "Q" & FORMAT(Calendar[Date], "Q")

            Expected Result
                Date	    Year	Month	Quarter
                01-Jan-2024	2024	January	Q1


Mark as Date Table
    PBI must know:
        Which table is official Date Table
            Select: Calendar Table
            Goto: Table TOols
            Click: Mark as Date Table
            Select Column
            Choose: Date
            Ok

            Calendar table becomes official Date Table.
            This enables advanced Time Intelligence functions

Create Relationship
    Connect:
    Calendar[Date]

    With:
    SalesData[OrderDate]

    Open: Model View
    Drag: Calendar[Date] to SalesData[OrderDate]

    1 -> *

Create Date-Based Visual
    Sales by Month
        Go to: Report View
        Select: Column Chart
        Drag: Month Sales

     Sales grouped by months.           

    We now have a professional Date Table connected to our sales data     