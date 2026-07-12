Download MSSQL Server with Workbench

Day 7 — SQL Fundamentals
Learning Goal
    Understand SQL basics used in Data Engineering
    Write SELECT queries
    Filter data using WHERE clause
    Sort data using ORDER BY
    Aggregate data using GROUP BY
    Filter aggregated results using HAVING
    Build a strong SQL foundation for PySpark and Data Engineering

We learned:
    ✔ File Handling
    ✔ Reading Files
    ✔ Writing Files
    ✔ CSV Processing
    ✔ Exception Handling
    ✔ Log File Analyzer
    ✔ Employee CSV Processing

Today we move into one of the MOST IMPORTANT skills in Data Engineering:
    SQL (Structured Query Language)

Part 1 — What is SQL?

    SQL is a language used to:

        Store data
        Retrieve data
        Update data
        Delete data
        Analyze data

    SQL is used in:

        Databases
        Data Warehouses
        Snowflake
        Databricks SQL
        PySpark SQL

Why SQL is Important for Data Engineers
    Almost every Data Engineering job requires SQL because:

        Data is stored in tables
        ETL pipelines use SQL logic
        Reporting systems depend on SQL
        PySpark SQL is widely used

Part 2 — Sample Student Database

    We will use a simple table:
    Table Name: students
        Table Structure
        id	name	age	city	marks
        1	Rahul	22	Pune	85
        2	Amit	23	Mumbai	90
        3	Neha	21	Pune	75
        4	Priya	22	Delhi	88
        5	Ravi	23	Mumbai	60

Part 3 — SELECT Statement
    Used to fetch data from table.

    Basic Syntax
        SELECT column_name 
        FROM table_name;

    Example 1 - * means all columns
            SELECT * 
            FROM students;

        Meaning
            Fetch all records from students table.

    Example 2

        SELECT name, marks 
        FROM students;

        Output
            Rahul | 85
            Amit | 90
            Neha | 75

    Hands-On 1
        Task:  Write queries:
            Select all columns
            Select only name and city
            Select id and marks

Part 4 — WHERE Clause
    Used to filter rows based on condition.

    SELECT *
    FROM table
    WHERE condition

    Get All students from CITY Pune
        SELECT * 
        FROM students
        WHERE city = 'Pune';


    Get All students from table who scored above 80
        SELECT *
        FROM students
        WHERE marks > 80

    
Hands-On 2
    Write queries:
        Students from Mumbai
        Students with marks > 70
        Students with age = 22



Part 5 — ORDER BY Clause
    Sort Data

    SELECT *
    FROM students
    ORDER BY column_name ASC/DESC;


    SELECT *
    FROM Customers
    ORDER BY age ASC;


Hands-On 3
    Write queries:

    Sort students by age
    Sort students by marks descending
    Sort students by city


Part 6 - Group By Clause

Group by city Pune

    I want total sales from PUNE
    
    SELECT SUM(amount)
    FROM Customers
    GROUP BY city;


    PUNE  5,00000
    MUMBAI 6,00000

Part 7 — HAVING Clause
    Used to filter grouped data

    WHERE -> fitlers rows BEFORE grouping
    HAVING -> filters AFTER grouping

    SELECt city, AVG(marks)
    FROM students
    GROUP BY city
    HAVING AVG(marks) > 60;

    PUNE   80
    Solapur 95



    SELECT country, AVG(age)
    FROM Customers
    GROUP BY country
    HAVING AVG(age) > 50;



Create Student Database

    Step 1 — Create Table
        CREATE TABLE students (
        id INT,
        name VARCHAR(50),
        age INT,
        city VARCHAR(50),
        marks INT
        );

    Step 2 — Insert Data
        INSERT INTO students VALUES
        (1, 'Rahul', 22, 'Pune', 85),
        (2, 'Amit', 23, 'Mumbai', 90),
        (3, 'Neha', 21, 'Pune', 75),
        (4, 'Priya', 22, 'Delhi', 88),
        (5, 'Ravi', 23, 'Mumbai', 60);

    Step 3 — Practice Queries
        Fetch all students
        Students with marks > 80
        Students from Pune
        Sort by marks
        Group by city
        Apply HAVING condition

    Mini Assignment
        Create Employee table
        Insert 5 records
        Perform:
            Filtering
            Sorting
            Aggregations