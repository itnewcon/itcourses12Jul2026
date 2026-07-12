SQL Fundamentals (ETL Testing)

Can an ETL Tester survive without SQL ? No
ETL Testin is mostly data validation

We compare:
    Source Database -> Target Database

And for that, we need SQL

Today we learn:
    SELECT
    WHERE
    ORDER BY
    DISTINCT

    You should be able to retrieve and filter data efficiently.


Employee Table:
        EmpID	Name	Department	Salary	City
        101	    Amit	IT	        50000	Pune
        102	    Priya	HR	        45000	Mumbai
        103	    Rahul	IT	        60000	Pune
        104	    Sneha	Sales	    55000	Nashik
        105	    Amit	IT	        50000	Pune


    CREATE TABLE Employee(
        EmpID INT PRIMARY KEY AUTO_INCREMENT,
        Name VARCHAR(50),
        Department VARCHAR(30),
        Salary INT,
        City VARCHAR(30)
    );


    Insert Record:
        INSERT INTO Employee VALUES
            (101,'Amit','IT',50000,'Pune'),
            (102,'Priya','HR',45000,'Mumbai'),
            (103,'Rahul','IT',60000,'Pune'),
            (104,'Sneha','Sales',55000,'Nashik'),
            (105,'Amit','IT',50000,'Pune');

SELECT Statement
    What is SELECT ? retrieve data from tables.
    Show all employees.

        SELECT *
        FROM Employee;

        Question:
            What does * mean? ALL Columns

    Retrieve only names.
        SELECT Name
        FROM Employee;        

    Which query retrieves EmpID and Salary?
        A.
        SELECT EmpID Salary

        B.
        SELECT EmpID, Salary
        FROM Employee;    



    Why ETL Testers use SELECT
        Tester uses SELECT for:
            Retrieve source/target records
            Compare values
            Validate transformations


Topic 2 : WHERE Clause
    Where filters records
        Give me only matching records
        SELECT *
        FROM table
        WHERE conditions;

    Example 1
        Show employees from Pune.

        SELECT *
        FROM Employee
        WHERE City='Pune';

    Example 2
        Salary greater than 50000.        

        SELECT *
        FROM Employee
        WHERE Salary > 50000;

    Find HR employees.        
        SELECT *
        FROM Employee
        WHERE Department='HR';

ETL Example
    Requirement:
        Employees with salary less than 30000 should not load.

        SELECT *
        FROM Employee_Target
        WHERE Salary < 30000;



ORDER BY
    What is ORDER BY?
    ORDER BY sorts data.
    ASC → Ascending
    DESC → Descending

Example 1
    Sort salary low to high.

    SELECT *
    FROM Employee
    ORDER BY Salary;

Example 2
    Highest salary first. 
        SELECT *
        FROM Employee
        ORDER BY Salary DESC;

How do you sort employee names alphabetically?        
    SELECT *
    FROM Employee
    ORDER BY Name;

ETL Example
    Tester may sort source and target before comparison.
    SELECT *
    FROM Employee_Target
    ORDER BY EmpID;


Topic 4 : DISTINCT
   What is DISTINCT?
        DISTINCT removes duplicates.     

        Show only unique values

    Example
        Show unique cities.    
            SELECT DISTINCT City
            FROM Employee;

        Unique Departments.
            SELECT DISTINCT Department
            FROM Employee;        

    Why would ETL testers use DISTINCT?            
        Identify duplicates    
        Get unique values
        Validate dimensions

        Correct
    
Combined Example:
    Find unique cities of employees earning more than 50000    

    SELECT DISTINCT City
    FROM Employee
    WHERE Salary > 50000
    ORDER BY City;

Real ETL Scenario
    Source:
        10000 Employee Records

    Requirement:
        Only unique active employees should load.    

        SELECT DISTINCT EmpID
        FROM Employee_Source
        WHERE Status='Active'
        ORDER BY EmpID

Hands-On Activity
    Task 1
        Display all employees.    

    Task 2
        Show only Pune employees.

    Task 3
        Show salaries highest first.

    Task 4
        Show unique cities.

    Task 5
        Show unique departments sorted alphabetically.

Summary
    SELECT
    WHERE
    ORDER BY
    DISTINCT
    SQL filter
    SQL sorting
    duplicate removal
    ETL validation queries

You can now retrieve, filter, sort, and analyze data efficiently using SQL fundamentals, 
which are essential skills for ETL Testing and data validation