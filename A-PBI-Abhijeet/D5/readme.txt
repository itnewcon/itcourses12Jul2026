Power Query Introduction
    So far, we have:
        Imported data
        Explored the Power BI interface
        Learned data profiling

Power Query
    In real-world projects, raw data is rarely clean.
    We often receive:
        Missing values
        Wrong formats
        Duplicate records
        Unnecessary columns

    Power Query helps us clean and transform data before analysis.
    data preparation consumes most of a data analyst’s time.


Learning Objectives:
    Understand ETL concepts
    Explain Power Query Editor
    Understand Query Settings
    Open Transform Data
    Rename queries
    Duplicate queries
    Create reference queries    

1. What is ETL?
    E - Extract
    T - Transform
    L - Load

    ETL Process
        Extract → Transform → Load


Extract

    Collect data from sources.
        Examples:
            Excel
            SQL Server
            CSV
            APIs

Transform
    Clean and modify data.

    Examples:
        Remove duplicates
        Change data types
        Split columns
        Rename columns

Load
    Load clean data into Power BI for reporting.

A company may receive sales files from different regions.
    Before analysis:
        Dates must be standardized
        Blank rows removed
        Column names corrected

    Power Query is the ETL engine of Power BI


2. Power Query Editor Overview
    Power Query Editor is the workspace where data transformation happens.

    Home → Transform Data

    Main Areas of Power Query
    Area	            Purpose
    Queries Pane	    Shows tables/queries
    Data Preview	    Shows dataset
    Ribbon	            Transformation tools
    Query Settings	    Applied steps

Every action you perform gets recorded as a step
    Examples:
        Changed Type
        Removed Columns
        Renamed Columns    

    Power Query remembers everything you do


3. Query Settings
   Query Settings stores transformation history.

    Properties
        Query Name
    Applied Steps
        Every transformation step 

    Step	        Meaning
    Source	        Original data source
    Navigation	    Selected sheet
    Changed Type	Data type conversion

    If you make a mistake, you can remove or edit steps easily


Hands-On Practical

Dataset we are using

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


1. Open Existing PBI File
    So we can Today we will perform transformations using Power Query

2. Open Transform Data
    Home -> Transform Data

    power query editor you will see

    in this professional data cleaning happens

3. Explore Power Query Interface
    Queries Pane (left side)
    Observe:
        Table name
        Query list    

    Data Preview (Center)
        Observe:
            Rows
            Columns
            Data values

    Query Settings (Right Side)
        Observe:
            Properties
            Applied Steps

    Every transformation we perform will appear here as a recorded step

4. Rename Query : Meaningful query names improve project readability
    Current Query name may be: Sheet 1
    RC query name
    Select Renae : SalesData

5. Observe Applied Steps : These are automatically created by Power BI.
    Activity

    In Query Settings, observe:
        Source
        Navigation
        Changed Type

6. Duplicate Query
    Duplicate creates a completely separate copy
    Changes made later will NOT affect original query

    RC on SalesData -> Duplicate
    A new query appears: SalesData(2)

7. Rename Dup Query to SalesData_Backup
    This acts like a backup copy

8. Create Reference Query
    reference creates a linked query
    If original data changes, referenced query updates automatically

    RC on SalesData
    Select Reference
    New query created:
        SalesData_Reference

    Duplicate	        Reference
    Independent copy	Linked copy
    No sync	            Auto updates
    Uses more memory	Efficient        


    In real-projects reference is commonly used for reusable transformations

9. Verify Reference Behavior
    In original query:
        Change Region Value: West -> West Zone

    Observe:
        Referenced query also updates automatically

    This proves reference queries stay connected to the source query

10. Delete Extra Queries
    RC unwanted query -> Delete

11. Close & Apply
    This loads transformed data back into PBI

Open Transform Data.
    Queries pane
    Data preview
    Query settings

Now rename Sheet1 to SalesData.

Now duplicate the query.

Rename duplicate to SalesData_Backup.

Now create a Reference query.

Rename it to SalesData_Reference.

Observe the difference carefully:

    Duplicate is independent
    Reference stays connected

Power Query is Power BI’s ETL engine
ETL = Extract, Transform, Load
Query Settings stores transformation history
Duplicate creates independent copy
Reference creates linked query
Power Query records every step automatically







