Append and Merge Queries

So far, we have learned:
    Data import
    Data cleaning
    Transformations
    Working with dates


Data is often stored in multiple files and tables
    Example:
        Customer data in one table
        Orders data in another table
        Monthly sales in separte excel sheets

    To analyze this data together, we use:
        Merge Queries
        Append Queries

    Today we will understand both concepts with complete details:

Learning Objectives:
    Understand Appends vs Merge
    Understand Join Types
    Merge customer and order tables
    Append monthly sales data
    Expand merged columns



1. Append vs Merge
    Merge Queries ?
       Merge combines columns from two tables based on a common key 


        Example
            CustomerID	    CustomerName
            C001	        Amit

        Merged with:
            CustomerID	    Sales
            C001	        12000

        Result:
            CustomerID	CustomerName	Sales
            C001	    Amit	        12000

    Merge works like SQL JOIN
        Append Queries ?
            Append adds rows from one table below another table

        Example
            January Sales:
                Month	    Sales
                Jan	        10000


            February Sales:
                Month	    Sales
                Feb	        15000

            After Append:
                Month	Sales
                Jan	    10000
                Feb	    15000

            Append combines tables vertically    

    Quick Comparison
        Feature	        Merge	        Append
        Combines	    Columns	        Rows
        Similar To	    JOIN	        UNION
        Requires Key	Yes	            No
        Use Case	    Related tables	Same structure tables            


2. Join Types
    Common Join Types
        Join Type	    Meaning
        Left Outer	    All rows from first table
        Right Outer	    All rows from second table
        Inner Join	    Matching rows only
        Full Outer	    All rows from both tables

PART 1 — MERGE QUERIES
    STEP 1: Create Customer Dataset
        Open Excel
            Create columns:
                | CustomerID | CustomerName | City |

        Copy Dataset
            CustomerID,CustomerName,City
            C001,Amit Sharma,Pune
            C002,Priya Singh,Mumbai
            C003,Rahul Verma,Bangalore
            C004,Sneha Iyer,Chennai
            C005,Arjun Patel,Ahmedabad
        Save As
            Customers.xlsx        


    STEP 2: Create Orders Dataset
        Open New Excel File
            Create columns:
                | OrderID | CustomerID | Product | Sales |

        Copy Dataset
            OrderID,CustomerID,Product,Sales
            1001,C001,Laptop,45000
            1002,C002,Mobile,30000
            1003,C003,Tablet,25000
            1004,C001,Chair,12000
            1005,C005,Bed,50000

        Save As
            Orders.xlsx

    STEP 3: Open Power BI
        Open PBI 
            Click: Blank Report

    Step 4 - Import both files
        Import Customers.xlsx
            Home → Get Data → Excel
        Select:
            Customers.xlsx
        Click Load
        
        Import Orders.xlsx
            Repeat:
            Orders.xlsx                            

        Now we have two separate tables

    STEP 5: Open Power Query
        Steps
        Click:
            Home → Transform Data

STEP 6: Merge Queries
    Goal
        Combine:
            Customer information
            Order information

    Using:
        CustomerID

        Steps
            Select:
                Orders Query
            Go to:
                Home → Merge Querie