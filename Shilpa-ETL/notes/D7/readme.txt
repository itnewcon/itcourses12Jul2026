Grouping Data

We learn an important SQL topic heavily used in ETL testing

Grouping Data
    Group By
    Having

How many employees belongs to each department?
COUNT() ? No

We need grouping
Today we learn how ETL testers validate grouped data, tools, summaries, and business
reports.

ETL Scenario
    Source Database
        ETL Process
            Target Database
                Reports/ Dashboards

    Total Sales by City
    Employee count by department
    Total revenue by product
    Customer count by region

    Grouping helps create these validations



Step 1: Create Employee Table
    CREATE TABLE Employee
    (
        EmpID INT,
        Name VARCHAR(50),
        Department VARCHAR(30),
        City VARCHAR(30),
        Salary INT
    );

Step 2: Insert Data
        INSERT INTO Employee VALUES
        (101,'Amit','IT','Pune',50000),
        (102,'Priya','HR','Mumbai',45000),
        (103,'Rahul','IT','Pune',60000),
        (104,'Sneha','Sales','Nashik',55000),
        (105,'Rohan','IT','Mumbai',40000),
        (106,'Pooja','HR','Pune',47000),
        (107,'Karan','Sales','Mumbai',52000);    

Step 3: Verify Data
        SELECT * FROM Employee;

Topic 1: Group By
    Group By groups rows together
    Combine similar rows into categories

    Example 1 : Count Employees Per Department
        SELECT Department, COUNT(*) AS TotalEmployees
        FROM Employee
        GROUP BY Department

    GroupBy gives totals per category


    Example 2 : Total Salary Per Department
        SELECT Department, SUM(Salary) As TotalSalary
        FROM Employee
        GROUP BY Department

    Example 3 : Average Salary Per City
    