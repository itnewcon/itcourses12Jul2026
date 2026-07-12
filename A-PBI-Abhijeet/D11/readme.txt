Data modeling basics

So far, we have learned:
    Data cleaning
    Transformations
    Power Query operations
    Append and Merge
    Aggregations    

Today, we move into one of the most important concepts in Power BI:
    Data Modeling

In real-world projects:
    Data comes from multiple tables
    Tables must be connected properly
    Relationships drive analysis

Today we will learn:
    Tables and Relationships
    Star Schema
    Snowflake Schema
    Creating Relationships manually
    Understanding the model diagram

Learning Objectives
    Understand relationships between tables
    Create relationships manually
    Understand Model View
    Analyze connected datasets
    Star Schema and Snowflake Schema

Tables and Relationships
    In PBI, different tables are connected using relationships

    Customers Table
    CustomerID	CustomerName
    C001	    Amit

    Orders Table
    OrderID	CustomerID	Sales
    1001	C001	12000

    Relationship
        CustomerID
        Connects both tables.

Why Relationships Matter
    Relationships allow:
        Combined reporting
        Filtering across tables
        Accurate calculations

Relationships are the backbone of Power BI models



2. Types of Relationships
    One-to-Many (Most Common)
        One customer can place many orders

        1 -> *

    Many-to-One
    
    Many-to-Many


Star Schema
    Star Schema is the recommended modeling approach in PBI

            Customers
               |
Products — Sales — Dates
               |
           Regions


    Fact Tables - Transaction Data
    Dimension Table - Descriptive data

    Fact Table:
        Sales

    Dimension Tables
        Customers
        Products
        Dates

    Benefits:
        Faster performance
        Cleaner model
        Easier reporting

        Most enterprise PBI projects use Star Schema

Snowflake Schema
    Snowflake schema is a more normalized version of Star Schema

        Sales

        Products

        Categories


STEP 1: Create Customers Dataset
    Open Excel
    Create columns:
        | CustomerID | CustomerName | Region |

    Copy Dataset
        CustomerID,CustomerName,Region
        C001,Amit Sharma,West
        C002,Priya Singh,East
        C003,Rahul Verma,South
        C004,Sneha Iyer,North
        C005,Arjun Patel,West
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
        1006,C004,Sofa,35000
    Save As
        Orders.xlsx

STEP 3: Open Power BI
    Click:
        Blank Report    

STEP 4: Import Both Files
    Import Customers.xlsx
        Home → Get Data → Excel
        Select:
            Customers.xlsx
        Click Load

    Import Orders.xlsx

        Repeat:
            Orders.xlsx

STEP 5: Open Model View
    Click:
        Model View Icon
        (relationship diagram icon on left side)

    You will see:
        Customers table
        Orders table

        Not connected yet.

STEP 6: Create Relationship Manually
    Goal
    Connect:
        CustomerID

    Between both tables.  

    Drag:
        CustomerID
        From:
            Customers Table

        To:
            Orders Table

Relationship Window Opens
    Configure
        First Table
        Customers

    Second Table
        Orders

    Cardinality
        One to Many 1:*

    Cross Filter Direction
        Single

    Make Relationship Active
        Checked
        Click OK

    1 ───── *
        Between tables.

        This means one customer can have many orders