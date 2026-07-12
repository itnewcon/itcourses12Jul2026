Transforming columns
    We have:
        imported data
        explored power query
        cleaned datasets

Today, we will learn another very important concept:

Column Transformations

In real-world projects, data is often not stored exactly how we need it.
    Full names stored in one column
    City and state stored separately
    Dates containing unnecessary details

Power Query helps us transform columns easily without writing code

Today we will learn:
    Split Columns
    Merge Columns
    Extract Operations

Learning Objectives
    Split one column into multiple columns
    Merge multiple columns into one
    Extract values from date columns
    Use transformation tools in Power Query

1. Split Columns
    Split column divides one column into multiple columns

    Full Name
    ABC  PQR

    First Name    Last Name
    ABC           PQR

    Common Split Options
    B Delimiter         Space, Comma
    By Number of characters     First 3 letters
    By positions                Custom Positions


    Split column is commonly used for names, emails, addresses, and codes


2. Merge Columns
    Merge Columns combines multiple columns into one

    City        State
    Pune        Maharashtra

    After
    Location
    Pune,Maharashtra


    Common Usage
        Address creation
        Full name creation
        Combined IDs

    Merge Columns helps create meaningful business fields.

3. Extract Operations
    Extract operations retrieve specific parts of data

    Common Extract Examples
    Extract Type	    Example
    Year from Date	    2024
    Month from Date     January
    Text Before Delimiter   Name before @

    Extraction simplifies reporting and analysis

STEP 1: Create New Dataset in Excel

    Open Excel

    Create columns:
    | FullName | City | State | OrderDate | Sales |
    FullName,City,State,OrderDate,Sales
    Amit Sharma,Pune,Maharashtra,2024-01-05,12000
    Priya Singh,Mumbai,Maharashtra,2024-02-10,15000
    Rahul Verma,Bangalore,Karnataka,2024-03-15,18000
    Sneha Iyer,Chennai,Tamil Nadu,2024-04-20,22000
    Arjun Patel,Ahmedabad,Gujarat,2024-05-12,25000

STEP 2: Save Excel File

    Save as:

    TransformData.xlsx

STEP 3: Open Power BI
    Open Microsoft Power BI

    Click:
    Blank Report

STEP 4: Import Excel File
    Steps
        Home → Get Data → Excel Workbook
    Select:
        TransformData.xlsx
    Select Sheet1
    Click:
        Load

STEP 5: Open Power Query
    Steps

    Click:
        Home → Transform Data

we will transform columns professionally using Power Query

HANDS-ON 1: Split Full Name
    Goal
    Convert:
        Amit Sharma

    Into:
        Amit
        Sharma

Steps
    Select:
        FullName Column
    Go to:
        Transform → Split Column
    Select:
        By Delimiter


    Configure
        Delimiter:
            Space

        Split at:
            Each occurrence of delimiter

        Click:
        OK


    Expected Result
        FullName.1	    FullName.2
        Amit	        Sharma

    Rename Columns

    Rename:
        FullName.1 → FirstName
        FullName.2 → LastName

    This is one of the most common real-world transformations.

HANDS-ON 2: Merge City and State
    Goal
        Combine:
            Pune
            Maharashtra

        Into:
            Pune, Maharashtra

    Select:
        City Column
        Hold:
            Ctrl
        Select:
            State Column   

        Now Go To
            Transform → Merge Columns                     

    Configure
        Separator:
        Comma

        New column name:
        Location

        Click:
        OK            

        Expected Result
            Location
            Pune, Maharashtra


        Merge Columns helps create readable business information.


HANDS-ON 3: Extract Year from Date
    Goal
        Extract:
            2024

        From:
            2024-01-05

    Select:
        OrderDate Column
            Go to:
            Add Column → Date
        Select:
            Year → Year

        Expected Result

    New column:
        Year

    Containing:
        2024            

    Also extract:
        Month
        Quarter
        Day        

STEP 6: Observe Applied Steps
    Activity

    Look at:
        Query Settings → Applied Steps

    Observe:
        Split Column by Delimiter
        Merged Columns
        Inserted Year        
    Power Query records every transformation automatically.

STEP 7: Close & Apply
    Steps

    Click:
    Home → Close & Apply

This loads transformed data into Power BI

STEP 8: Verify in Data View
    Activity

    Go to:
        Data View

    Verify:
        FirstName
        LastName
        Location
        Year


Summary:
    Split Columns divides one column into multiple columns
    Merge Columns combines multiple columns
    Extract Operations retrieve specific information
    Power Query transformations are step-based
    Date extraction is commonly used in reporting        

Assignment

    Using same dataset:
        Split FullName
        Merge City and State
        Extract:
            Year
            Month
        Save project as:
            Day7_ColumnTransformations.pbix    

Interview Questions
    What is Split Column?
    What is Merge Column?
    Why are extract operations useful?
    How do you extract year from a date?
    What is delimiter in Power Query?            