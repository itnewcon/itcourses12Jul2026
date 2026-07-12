Aggregate Functions
    Learn how ETL Testers use aggregate functions to validate record counts, totals, averages,
    and data integrity between source and target systems

Today we learn something ETL testers use almost every day.

Aggregate Functions
    Suppose source system has 50000 records and
    target system has 49,980 records

    how will you identify the issue quickly ?

    Count records
    Compare totals
    Validate summaries

    Aggregate functions help us summarize large amounts of data quickly.

    Today we learn:
        COUNT()
        SUM()
        AVG()
        MAX()
        MIN()

    ETL Scenario
        Source Database
            ETL Process
                Target Database

        Tester must validate:
            Did all records load ?
            Did totals remain same ?
            Did value change ?
            Are extreme values missing ?

        Aggregate functions answers these questions.

   
Step 1: Create Table
    CREATE TABLE Employee
    (
    EmpID INT,
    Name VARCHAR(50),
    Department VARCHAR(30),
    Salary INT,
    Bonus INT
    );


Step 2: Insert Data
    INSERT INTO Employee VALUES
    (101,'Amit','IT',50000,5000),
    (102,'Priya','HR',45000,3000),
    (103,'Rahul','IT',60000,6000),
    (104,'Sneha','Sales',55000,4500),
    (105,'Rohan','IT',40000,2000);

SELECT * FROM Employee;


Count()
    What is COUNT() ?
        coutns rows
        how many records exist

    SELECT COUNT(*)
    FROM Employee

    Output: 5

    How many employees belong to IT?


ETL Usage
    Tester validates:
        Source:
            10000 records
        
        Target:
            10000 records

        SELECT COUNT(*) FROM Source_Table;
        SELECT COUNT(*) FROM Target_Table;

        if equal: Pass


What is SUM()
    SUM adds numeric values
        Calculate total

        SELECT SUM(Salary)
        FROM Employee;

        Output:
            2500000

    ETL Example
        Total Sales amount should remain same after loading

        Source:
            SELECT SUM(SalesAmount)
            FROM Sales_Source;

        Target:
            SELECT SUM(SalesAmount)
            FROM Sales_Target;    

        Mismatch means:
            Data issue


AVG()
    What is AVG() ?
        average
        total/count

    SELECT AVG(Salary)
    FROM Employee;        

    Output: 50000

    Why Compare averages ?
        Detect anomalies
        Detect transformation errors
        Validate calculations
    Correct

MAX()
    What is MAX()
    returns highest value

    SELECT MAX(Salary)
    FROM Employee;

    Output:
        60000

    Why verify MAX Values ?
        Missing high-value records can indicate incomplete loading

    SELECT MAX(Salary)
    FROM Source;

    SELECT MAX(Salary)
    FROM Target;

    
MIN()
    What is MIN()
    returns highest value

    SELECT MIN(Salary)
    FROM Employee;

    Output:
        20000

    Why verify MIN Values ?
        Missing low-value records can indicate incomplete loading

    SELECT MIN(Salary)
    FROM Source;

    SELECT MIN(Salary)
    FROM Target;

    Used to verify lower-bound data consistency

Data Reconciliation Queries
    Data reconciliation means:
        Compare Source vs Target

    Record Count Validation

    Total Validation


    Maximum validation

    Complete Reconcilation query

    SELECT
    count(*) as Total_Employees,
    SUM(Salary) AS Total_Salary,
    AVG(Salary) AS Avg_Salary,
    Max(Salary) AS Highest_Salary,
    Min(Salary) AS Lowest_Salary
    FROM Employee            


Hands-On Activities
    Task 1
        Count records.
            SELECT COUNT(*)
            FROM Employee;

    Task 2
        Calculate total salary.
            SELECT SUM(Salary)
            FROM Employee;
    Task 3
        Calculate average bonus.
            SELECT AVG(Bonus)
            FROM Employee;

    Task 4
        Find highest salary.
            SELECT MAX(Salary)
            FROM Employee;

    Task 5
        Find lowest bonus.

        SELECT MIN(Bonus)
        FROM Employee;

Interactive Quiz
    Q1
    Which function counts rows?
    A. AVG
    B. COUNT
    C. SUM

    Q2
    Which function calculates totals?
    A. MIN
    B. MAX
    C. SUM


    Q3
    Which function returns largest value?
    A. MAX
    B. AVG
    C. COUNT


    Q4
    Which function returns average?
    A. AVG
    B. SUM
    C. MIN
