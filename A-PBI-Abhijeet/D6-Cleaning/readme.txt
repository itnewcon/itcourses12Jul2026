we learned about Power Query and ETL concepts

We move into one of the most important real0world activities in data analytics

Data cleaning   
    In real projects, data is rarely perfect

    You may find:
        Blank rows
        Duplicate records
        Extra spaces
        Incorrect spellings
        Inconsistent values

    Before building dashboards we must clean the data properly


Clean data = reliable reports

Learning Objectives 
    Understand data quality best practices
    Perform common cleaning operations
    Remove blank rows
    Remove duplicate records
    Replace incorrect values
    Trim and Clean text columns [ "AB C"]

PowerBI


1. Data Quality Best Practices
    Good analytics starts with good data

    Best practices

    Remove blanks  -  Avoid missing information
    Remove duplicates - Prevent incorrect total
    Correct data types - Ensure accurate calculations [ e.g. age is string ]
    Standardize text - Maintain consistency
    Validate values - Detect errors

    Example:
        Blank rows  -  empty records
        Duplicate records - same order repeated
        Extra spaces  -  " West "  [  group by "West"]   
        Wrong Spelling - "Tecnilogy" 


    Even small data issues can create wrong business decisions


2. Common Cleaning Operations
    Frequently Used Operations
        Remove Rows - Delete unnecessary data        
        Remove Duplicates Keep unique records
        Replace Values - Correct mistakes
        Trim Text - Remove extra spaces
        Clean Text - Remove hidden characters

    Power Query makes cleaning data easy using built-in transformations




Hands-On Practical

We will modify excel dataset intentionally
Add:
    One blank row
    One duplicate row
    One extra space
    One wrong spelling

    2024-02-05, West ,Technology,Mobile,30000,6000,4
    2024-02-10,East,Technlogy,Notebook,5000,1200,10

    One duplicate rows

Step 1 : Open Power BI File
    Open: blank report

Step 2 : Open Power Query Editor
    Home -> Transform Data

    Now we will clean messy real-world data

Step 3 : Remove Blank Rows
    Home -> Remove Rows -> Remove Blank Rows

    This removes rows where all columns are empty

    Blank rows can affect calculations and relationships            


Step 4 - Remove Duplicate Rows
    Select all columns
    Go to: Home -> Remove Rows -> Remove Duplicates

    Duplicate rows create incorrect totals and misleading reports

    Always check for duplicates before analysis

Step 5 - Replace incorrect values
    Select -> Category Column
    Right click Replace Values 
    Replace: Technlogy to Technology

    Ok

    This standardizes category names

Step 6 - Trim Extra Spaces
    West

    Select -> Region Column
    Go to: Transform -> Format -> Trim

    Tim removes extra spaces before and after text

    Extra spaces can break filters and relationships

Step 7 - Clean Text
    Select: Region Column
    Go to: Transform -> Format -> Clean

    Clean removes hidden non-printable characters

    Trim -> Removes spaces
    Clean -> Removes hidden characters                           

Step 8 - Observe Applied Steps 
    Look at:
    Query Setings -> Applied Steps

    Observe:
        Removed Blank Rows
        Removed Duplicates
        Replace Value
        Trimmed Text

    Power Query records every cleaning action automatically

STEP 9: Verify Cleaned Data
    Activity

    Check:
        No blank rows
        No duplicates
        Correct spelling
        Proper formatting        

Step 10 : Close and Apply
    Click: Close and Apply
    This loads cleaned data into PBI


Step 11: Validate in Data View
    Go to:
        Data View
    
    Verify:
        Clean Region values
        Correct categories
        No duplicate records



Data cleaning is essential for accurate reporting
Blank rows should be removed
Duplicates cause incorrect analysis
Replace Values corrects inconsistent data
Trim removes extra spaces
Clean removes hidden characters


Assignment

Modify dataset intentionally:

Add blank row
Add duplicate row
Add extra spaces
Add spelling mistake

Then:
    Remove blanks
    Remove duplicates
    Replace incorrect values
    Apply Trim and Clean
    Save file as:
    Day6_DataCleaning.pbix

