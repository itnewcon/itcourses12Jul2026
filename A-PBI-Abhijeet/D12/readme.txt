Relationship Types
    In previous session, we learned:
        Data Modeling
        Relationships
        Star Schema
        Model View

    Today we'll go deeper into relationships and Understand different relationship
    types in PowerBI

    This is extremely important because incorrect relationships 
    can produce wrong reports and calculations.

Today we’ll learn:
    One-to-One relationships
    One-to-Many relationships
    Many-to-Many relationships
    Cardinality
    Cross-filter direction    

Learning Objectives
    Understand different relationship types
    Configure relationship Cardinality
    Set cross-filter direction
    Understand filterning behavior between tables
    Build proper relationships in PowerBI


One-to-One
    In One-to-One relationship, each value appears only once in both tables
        EmployeeID	Name
        E001	    Amit


One-to-Many Relationship   1 → *
    One record in first table relates to many records in second table

    Customers Table
        CustomerID	CustomerName
        C001	    Amit

    Orders Table
        OrderID	CustomerID
        1001	C001
        1002	C001

    One customer can place many orders.

Many-to-Many Relationship  * ↔ *
    Multiple records on both sides can match

    Students Table
        Student
        Amit
        Priya

    Courses Table
        Course
        Power BI
        SQL


    One student can join many courses.
    One course can have many students.





Cardinality
    Cardinality defines the relationship type
    Cardinality controls how tables relate to each other.

    Cardinality	    Meaning
    One-to-One	    1:1
    One-to-Many	    1:*
    Many-to-One	    *:1
    Many-to-Many	:     

Cross-Filter Direction  
    Cross-filter direction controls how filters move between tables.
    Type	Meaning
    Single	One-direction filtering
    Both	Two-direction filtering


Single Direction
    Recommended for:
        Better performance
        Simpler models

Both Direction
    Useful for:
        Complex analysis
        Special filtering cases

    But may create ambiguity.

Hands-On Practical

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
    Save As
        Customers.xlsx

STEP 2: Create Orders Dataset
    Open New Excel File

    Create columns:

        | OrderID | CustomerID | Product | Sales |

    Copy Dataset
        OrderID,CustomerID,Product,Sales
        1001,C001,Laptop,45000
        1002,C001,Mobile,30000
        1003,C002,Tablet,25000
        1004,C003,Chair,12000
        1005,C004,Sofa,35000
        1006,C004,Bed,50000
    Save As
        Orders.xlsx        

STEP 3: Open Power BI
    Click: Blank Report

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
    Click: Model View Icon

STEP 6: Create Relationship
    Goal: Connect:
        CustomerID between tables

    Drag:
        CustomerID

        from Customers -> Orders


relationship window opens
    HANDS-ON 1: Configure Cardinality
        Observe PBI may select: One-to-Many

        because:
            Customers table has unique CustomerID
            Orders table has repeated CustomerID

        Manual Configuration
            Cardinality

            Select:
                One to Many (1:*)

        This is the most common business relationship


    Hands-On 2 : Configure Cross-Filter Direction
        Select: Single

        Filters flow:
            Customers -> Orers
            Ok
        
        Relationship line shows:
            1 ───── *
            
        Edit Relationship
            Steps
                Double-click relationship line
                OR
                Home → Manage Relationships

        Activity
            Observe:
                Cardinality
                Cross-filter direction
                Active relationship                

            This window controls relationship behavior.                