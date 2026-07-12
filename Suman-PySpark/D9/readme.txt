SQL Window Functions

Learning Goal
    Understand analytical SQL processing
    Use ROW_NUMBER()
    Use RANK()
    Use DENSE_RANK()
    Use LEAD()
    Use LAG()
    Perform ranking and trend analysis
    build reports commonly used in DE and Analytics.

Today we learn one of the most important SQL topics used in:
    Data Engineering
    Analytics
    Reporting
    Snowflake
    Databricks SQL
    PySpark SQL

    Window Functions

Part 1 - What are Window Functions ?
    Window functions perform calculations across a set of rows while still returning
    individual rows.

    Unlike GROUP BY:

    GROUP BY
        Combines rows
        Returns summarized data

    Window Functions    
        keep all rows
        add analytical calculations

    Example

Employee Table
    Emp_ID	Name	Salary
    101	    Rahul	50000
    102	    Amit	70000
    103	    Neha	70000
    104	    Priya	90000

Window Function Syntax
    SELECT column_name,
    WINDOW_FUNCTION() OVER(
        ORDER BY column_name
    )
    FROM table_name;

Part 2 — ROW_NUMBER()
    Assigns unique sequential numbers. 
    Even duplicate values get different numbers.

    SELECT Name, Salary,
    ROW_NUMBER() OVER(
        ORDER BY Salary DESC
    )  AS Row_Num
    FROM Employees


Output
    Name	Salary	Row_Num
    Priya	90000	1
    Amit	70000	2
    Neha	70000	3
    Rahul	50000	4    

Duplicates still receive unique numbers.
    Amit = 2
    Neha = 3

    
