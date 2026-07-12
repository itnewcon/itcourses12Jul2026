Subqueries

Suppose business asks:
    Find employees earning more than average salary.

    Can we solve this using a simple WHERE condition ? No
    First we need average salary, then compare employee

    Subqueries help in getting what we need from database

    Nested Queries
    Correlated Queries


Source Database
    ETL Processing
        Target Database

    Tester want to validate:
        Missing records
        Duplicate records
        Above-average transactions
        Mismatched values
        Records existing in one table but not another

    Subqueries help perform these validations

CREATE TABLE Employee
(
    EmpID INT,
    Name VARCHAR(50),
    Department VARCHAR(30),
    Salary INT,
    City VARCHAR(30)
);

INSERT INTO Employee VALUES
(101,'Amit','IT',50000,'Pune'),
(102,'Priya','HR',45000,'Mumbai'),
(103,'Rahul','IT',60000,'Pune'),
(104,'Sneha','Sales',55000,'Nashik'),
(105,'Rohan','IT',40000,'Mumbai'),
(106,'Pooja','HR',47000,'Pune');

Verify Data:
    SELECT *
    FROM Employee

Part 1: What is a Subquery ?
    Query inside another query

    Outer Query
        Inner Query executes first
            Result passed outside

Nested Queries
    Inner Query first then Outer Query Next

Employees Earning more than average salary

    SELECT AVG(Salary)
    FROM Employee


    SELECT Name, Salary
    FROM Employee
    WHERE Salary > {
        SELECT AVG(Salary)
        FROM Employee
    }

Highest Salary Employee

Lowest Salary Employee

Employees From Same Cities as HR Employees


Max Salry from HR 
    SELECT *
    FROM Employee
    WHERE Department = "HR" AND Salary =
        (
            SELECT MAX(Salary)
            FROM Employee
            WHERE Department = "HR"
        );



Create Database
    CREATE DATABASE sql_testing_lab;
    use sql_testing_lab;


    CREATE TABLE source_transaction(
        transaction_id INT,
        customer_id INT,
        amount DECIMAL(10,2),
        transaction_date DATE
    );

    Insert Source Data
    INSERT INTO source_transactions
    VALUES
    (101,1,5000,'2026-06-01'),
    (102,2,7000,'2026-06-01'),
    (103,3,15000,'2026-06-02'),
    (104,4,20000,'2026-06-02'),
    (105,5,8000,'2026-06-03'),
    (105,5,8000,'2026-06-03'); 

    SELECT * FROM source_transactions;


Step 5: Create Target Table
    Suppose ETL loaded data into another system.
    Run:
        CREATE TABLE target_transactions (
            transaction_id INT,
            customer_id INT,
            amount DECIMAL(10,2),
            transaction_date DATE
        );

    Step 6: Insert Target Data
        Run:
            INSERT INTO target_transactions
            VALUES
            (101,1,5000,'2026-06-01'),
            (102,2,7500,'2026-06-01'),    -- mismatched amount
            (103,3,15000,'2026-06-02'),
            (106,6,9000,'2026-06-03');    -- extra record

        Verify:
            SELECT * FROM target_transactions;

Testing Scenario 1: Find Missing Records

    Requirement
        Tester wants to identify records present in Source but missing in Target.

    Example:
        Source → 101 102 103 104 105
        Target → 101 102 103 106

    Missing:
        104
        105
        Solution

    Run:
        SELECT s.*
        FROM source_transactions s
        LEFT JOIN target_transactions t
        ON s.transaction_id = t.transaction_id
        WHERE t.transaction_id IS NULL;

    Output:
        transaction_id
        104
        105
        105

    Note:
        LEFT JOIN
        returns all Source records.

        If Target does not have matching records,
        Target columns become NULL.




Final Validation Summary
Test Case	                SQL Used	        Expected Result
Missing Records	            LEFT JOIN + NULL	104, 105
Duplicate Records	        GROUP BY HAVING	    105
Above Average Transactions	Subquery	        103, 104
Mismatched Values	        INNER JOIN	        102
Extra Target Records	    LEFT JOIN + NULL	106
Record Count Validation	    COUNT()	            6 vs 4
Exact Matches	            INNER JOIN	        101, 103