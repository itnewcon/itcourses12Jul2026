Advanced SQL queries
    In Session 4, we learned: SQL basics (CRUD, tables, keys)
    But today we move to real-world SQL: Advanced Queries

    If data is in multiple tables, how do we combine it?
        customers
            Customers:
            id	name
            1	Rahul
            2	Amit
        orders
            order_id	customer_id	    amount



Using JOINS

    PART 1: JOINS
        Joins are used to: Combine data from multiple tables

        Customers table
        Orders table

We want:
    Which customer placed which order

    Tables Example
        Customers
            id	name
            1	Rahul 
            2	Amit

        Orders
            order_id	customer_id	    amount
            101	        1	            500

INNER JOIN
    Only matching records
    Common data only

            1	Rahul  500

        SELECT c.name, o.amount
        FROM customers c
        INNER JOIN orders o
        ON c.id = o.customer_id;

        Returns matching data



LEFT JOIN
    All from left + matching from right
    
    1	Rahul  500
    2	Amit   null

    SELECT c.name, o.amount
    FROM customers c
    LEFT JOIN orders o
    ON c.id = o.customer_id;

    All customers shown
    Even if no orders


Difference between INNER JOIN and LEFT JOIN?


Which join returns only matching data ?
    INNER JOIN



Self Join
    Self join means:
        You use same table twice
        give it different aliases
        join based on relationship inside the same table

    


    employees

    id	name	manager_id
    1	Amit	NULL
    2	Neha	1
    3	Rahul	1
    4	Priya	2

    SELECT e.name AS employee, m.name AS manager
    FROM employee e
    LEFT JOIN employee m
    ON  e.manager_id = m.id

        employees e -> first copy of table employee
        employees m -> second copy (manager)
        e.manager_id = m.id -> link employee to their manager
        LEFT JOIN -> shows all employees (even if no manager)

    employee	manager
    Amit	    NULL
    Neha	    Amit
    Rahul	    Amit
    Priya	    Neha



    Task: Same City Customer

        customers
            id	name	city
            1	A	    Pune
            2	B	    Pune
            3	C	    Mumbai



Part 2: Subqueries
    A subquery is a query inside another query
    
    Example:
        Find orders greater than average

        Select * from orders
        where amount > ( Select avg(amount) from orders )

        Inner query runs first
        Outer query uses result


CTE (Common Table Expression)
    CTE is like a temporary result set.

    Easier than subqueries
    More readable

    
    WITH high_orders AS (
            SELECT * 
            FROM orders 
            WHERE amount > 500
    )

    SELECT * FROM high_orders;

    Like creating temporary table
    Used for complex queries

    “Why CTE better than subquery?”
    readability


Window Functions
    What is a Window Function ?
        Performs calculations on rows.
        But does NOT remove rows

        Very important for:
            Data Analysts
            Data Engineers
            ETL Developers
            SQL Interviews


        Create Analytics Table
            CREATE TABLE sales (
                name VARCHAR(50),
                city VARCHAR(50),
                amount INT
            );

        Insert Data
            INSERT INTO sales VALUES
            ('Amit','Pune',500),
            ('Neha','Pune',700),
            ('Rahul','Mumbai',400),
            ('Priya','Mumbai',900);


        Verify
            SELECT *
            FROM sales;

        Rank() : Rank highest sales

        SELECT name, amount, RANK() OVER (
            ORDER BY amount DESC
        ) AS rank_no

        FROM sales;

        Output
        name	amount	rank_no
        Priya	900	    1
        Neha	700	    2
        Amit	500	    3
        Rahul	400	    4


    Group By : Reduced Rows
    Window Function: Not Reduced

    Group by Output: Summary
    WindowFunction: Full data + extra column


orders
name	city	amount
Amit	Pune	500
Neha	Pune	700
Rahul	Mumbai	400
Priya	Mumbai	900

1. RANK()
    SELECT name, amount
    RANK() OVER (ORDER BY amount DESC) AS rank
    FROM orders;

    Output
    name	amount	rank
    Priya	900	    1
    Neha	700	    2
    Amit	500	    3
    Rahul	400	    4    


2. ROW_NUMBER()
    SELECT name,
    ROW_NUMBER() OVER (ORDER BY amount DESC) AS row_num
    FROM sales;

    Always gives unique number (no ties)

    name	row_num
    Priya	1
    Neha	2
    Amit	3
    Rahul	4

    Always gives unique number (no ties)


    RANK    
        Rahul 1
        Nishita 2
        Akhila  2
        Mohan  4

        900 → 1
        700 → 2
        700 → 2
        500 → 4
        Ties share rank
        Ranks skip numbers

    ROW_NUMBER
        Always unique
        Never skips

        900 → 1
        700 → 2
        700 → 3
        500 → 4


3. PARTITION by

    Think of PARTITION BY as:
        Divide the data into groups, perform calculations within each group, but do NOT collapse the rows.'
        Unlike GROUP BY, window functions preserve all records

    SELECT name, city, amount,
    RANK() OVER (PARTITION BY city ORDER BY amount DESC) AS rank
    FROM orders

    Output
        name	city	amount	rank
        Neha	Pune	700	    1
        Amit	Pune	500	    2
        Priya	Mumbai	900	    1
        Rahul	Mumbai	400	    2

    Idea:
        Ranking is done inside each city

    Example 1: Rank Employees Within Each Department
        Problem Statement

        A company wants to know:

        Who are the top earners in each department?

        Step 1: Create Database
        CREATE DATABASE company_analytics;

        Execute.

        Step 2: Use Database
        USE company_analytics;
        Step 3: Create Employees Table
        CREATE TABLE employees (
            emp_id INT PRIMARY KEY,
            emp_name VARCHAR(50),
            department VARCHAR(50),
            salary INT
        );
        Step 4: Insert Data
        INSERT INTO employees VALUES
        (1,'Amit','HR',60000),
        (2,'Neha','HR',80000),
        (3,'Rahul','IT',90000),
        (4,'Priya','IT',75000),
        (5,'Kiran','Finance',85000),
        (6,'Sneha','Finance',70000);
        Verify Data
        SELECT * FROM employees;
        emp_id	emp_name	department	salary
        1	Amit	HR	60000
        2	Neha	HR	80000
        3	Rahul	IT	90000
        4	Priya	IT	75000
        5	Kiran	Finance	85000
        6	Sneha	Finance	70000
        Solution Using PARTITION BY
        SELECT
            emp_name,
            department,
            salary,
            RANK() OVER (
                PARTITION BY department
                ORDER BY salary DESC
            ) AS dept_rank
        FROM employees;
        Output
        emp_name	department	salary	dept_rank
        Neha	HR	80000	1
        Amit	HR	60000	2
        Rahul	IT	90000	1
        Priya	IT	75000	2
        Kiran	Finance	85000	1
        Sneha	Finance	70000	2
        Explanation

        SQL divides employees into departments.

        HR
        IT
        Finance

        Ranking starts again from 1 inside each department.

    Example 2: Find Highest Scoring Student in Each Class
        Problem Statement
            School wants: Rank students within their classes.

        Create Table
            CREATE TABLE students (
                student_id INT PRIMARY KEY,
                student_name VARCHAR(50),
                class_name VARCHAR(20),
                marks INT
            );
        Insert Data
            INSERT INTO students VALUES
            (1,'Riya','Class A',88),
            (2,'Arjun','Class A',95),
            (3,'Meera','Class A',75),
            (4,'Vikram','Class B',92),
            (5,'Pooja','Class B',85),
            (6,'Aman','Class B',80);
        Query
            SELECT
                student_name,
                class_name,
                marks,
                RANK() OVER (
                    PARTITION BY class_name
                    ORDER BY marks DESC
                ) AS class_rank
            FROM students;

        Output
            student_name	class_name	marks	class_rank
            Arjun	        Class A	    95	    1
            Riya	        Class A	    88	    2
            Meera	        Class A	    75	    3
            Vikram	        Class B	    92	    1
            Pooja	        Class B	    85	    2
            Aman	        Class B	    80	    3



    Group By vs Window Function
        GROUP BY
            Combines rows
            Gives summary (SUM, COUNT)
            Fewer rows

        WINDOW FUNCTION
            Keeps all rows
            Adds extra calculation column

        Example: Total Sales by City Without Losing Rows
        Problem Statement
            Management asks:
            Show every sale along with the total sales of that city.

            CREATE TABLE city_sales (
                sales_id INT PRIMARY KEY,
                salesperson VARCHAR(50),
                city VARCHAR(50),
                amount INT
            );

            Insert Data
                INSERT INTO city_sales VALUES
                (1,'Amit','Pune',500),
                (2,'Neha','Pune',700),
                (3,'Rahul','Mumbai',400),
                (4,'Priya','Mumbai',900);


        GROUP BY Solution
            SELECT city, SUM(amount) AS total_sales
            FROM city_sales
            GROUP BY city;

        Output
            city	total_sales
            Mumbai	1300
            Pune	1200


        WINDOW FUNCTION Solution
            SELECT salesperson, city, amount,
                SUM(amount) OVER (
                    PARTITION BY city
                ) AS city_total
            FROM city_sales;
            
            Output
            salesperson	city	amount	city_total
            Rahul	    Mumbai	400	    1300
            Priya	    Mumbai	900	    1300
            Amit	    Pune	500	    1200
            Neha	    Pune	700	    1200


        GROUP BY:
            City Summary

        Window:
            Detailed Rows + Summary Together

        


    Example 4: Running Total of Sales
        Problem Statement
            Finance team asks:
            Show cumulative sales within each city.

        Query
            SELECT
                salesperson,
                city,
                amount,
                SUM(amount) OVER (
                    PARTITION BY city
                    ORDER BY sales_id
                ) AS running_total
            FROM city_sales;

        Output
            salesperson	city	amount	running_total
            Rahul	Mumbai	400	400
            Priya	Mumbai	900	1300
            Amit	Pune	500	500
            Neha	Pune	700	1200
        Explanation
            Mumbai:
                400
                400 + 900 = 1300

            Pune:
                500
                500 + 700 = 1200


    Example 5: Average Salary by Department
        Problem Statement

        HR asks:
            Show employee salary along with department average salary.

        Query
            SELECT
                emp_name,
                department,
                salary,
                AVG(salary) OVER (
                    PARTITION BY department
                ) AS dept_avg_salary
            FROM employees;

        Output
            emp_name	department	salary	dept_avg_salary
            Amit	    HR	        60000	70000
            Neha	    HR	        80000	70000
            Rahul	    IT	        90000	82500
            Priya	    IT	        75000	82500
            Kiran	    Finance	    85000	77500
            Sneha	    Finance	    70000	77500

Example 6: Find Highest Sale in Each City
    Problem Statement
    Business asks:
        Show every sale and highest sale of that city.

    Query
        SELECT
            salesperson,
            city,
            amount,
            MAX(amount) OVER (
                PARTITION BY city
            ) AS city_highest_sale
        FROM city_sales;
    Output
        salesperson	city	amount	city_highest_sale
        Rahul	    Mumbai	400	    900
        Priya	    Mumbai	900	    900
        Amit	    Pune	500	    700
        Neha	    Pune	700	    700

    Example 7: Find Lowest Sale in Each City
        Problem Statement
        Management asks:
            Show every sale and lowest sale in that city.

        Query
            SELECT
                salesperson,
                city,
                amount,
                MIN(amount) OVER (
                    PARTITION BY city
                ) AS city_lowest_sale
            FROM city_sales;
        Output
            salesperson	city	amount	city_lowest_sale
            Rahul	    Mumbai	400	    400
            Priya	    Mumbai	900	    400
            Amit	    Pune	500	    500
            Neha	    Pune	700	    500

Example 8: Number of Employees in Each Department
    Problem Statement
    HR asks:
        Show each employee and the number of employees in their department.

    Query
        SELECT
            emp_name,
            department,
            COUNT(*) OVER (
                PARTITION BY department
            ) AS department_count
        FROM employees;

    Output
        emp_name	department	department_count
        Amit	HR	2
        Neha	HR	2
        Rahul	IT	2
        Priya	IT	2
        Kiran	Finance	2
        Sneha	Finance	2

    
    
Interview Questions
    Q1. Why use PARTITION BY?
        Answer
        To divide data into groups for window calculations without reducing rows.
        
    Q2. Does PARTITION BY reduce rows?
        Answer No.
        It preserves all rows.

    Q3. Can PARTITION BY work without ORDER BY?
        Answer Yes.

        Functions like SUM, AVG, COUNT can use only PARTITION BY.

        Example:
            SUM(amount) OVER (PARTITION BY city)

    Q4. When do we use ORDER BY inside OVER()?
        Answer
            When sequence matters.

        Examples:
            Running totals
            Ranking
            ROW_NUMBER
            LAG
            LEAD

Quick Revision
    Requirement	                        Solution
    Rank employees within department	RANK() + PARTITION BY
    Department average salary	        AVG() OVER
    City total sales	                SUM() OVER
    Running total	                    SUM() OVER + ORDER BY
    Highest sale per city	            MAX() OVER
    Lowest sale per city	            MIN() OVER
    Employee count by department	    COUNT() OVER
    
    
    Dataset Tables
            Customers
                CREATE TABLE customers(
                id INT,
                name VARCHAR(50)
                );

            Orders
                CREATE TABLE orders(
                order_id INT,
                customer_id INT,
                amount INT
                );

        Tasks
            Task 1 — JOIN
            Show customer name with order amount

            Task 2 — Subquery
            Find orders above average

            Task 3 — CTE
            Create high_orders table

            Task 4 — Window Function
            Rank orders by amount





PART 2: SUBQUERIES
    A subquery is a query inside another query.

    Example
        Find orders greater than average

    Query
        SELECT * FROM orders
        WHERE amount > (SELECT AVG(amount) FROM orders);

        Inner query runs first
        Outer query uses result

    Can we use subquery inside SELECT?

PART 3: CTE (Common Table Expression)

    CTE is like a temporary result set.
        Easier than subqueries
        More readable

    Example
        WITH high_orders AS (
        SELECT * FROM orders WHERE amount > 500
        )
        SELECT * FROM high_orders;

    Like creating temporary table
    Used for complex queries

    Why CTE better than subquery?   
        readability



PART 4: WINDOW FUNCTIONS
    This is very important for analytics and interviews.

    Use Case
        Rank customers
        Running total
        Top N records

    Example: RANK
        SELECT name, amount,
        RANK() OVER (ORDER BY amount DESC) AS rank
        FROM orders;

        Does not group data
        Works on full dataset

    ROW_NUMBER
        SELECT name,
        ROW_NUMBER() OVER (ORDER BY amount DESC) AS row_num
        FROM orders;

    PARTITION BY
        SELECT name, city, amount,
        RANK() OVER (PARTITION BY city ORDER BY amount DESC) AS rank
        FROM orders;

        Ranking inside each city

    Difference between GROUP BY and WINDOW?
        GROUP BY → reduces rows
        WINDOW → keeps rows


    HANDS-ON PRACTICE
        Dataset Tables
            Customers
                CREATE TABLE customers(
                id INT,
                name VARCHAR(50)
                );

            Orders
                CREATE TABLE orders(
                order_id INT,
                customer_id INT,
                amount INT
                );

        Tasks
            Task 1 — JOIN
            Show customer name with order amount

            Task 2 — Subquery
            Find orders above average

            Task 3 — CTE
            Create high_orders table

            Task 4 — Window Function
            Rank orders by amount



Q1
Difference between INNER JOIN and LEFT JOIN?

Q2
What is subquery?

Q3
CTE vs Subquery?
    CTE is more readable

Q4
Window vs GROUP BY?
    Window does not reduce rows

Q5
ROW_NUMBER vs RANK?
    RANK skips numbers
    ROW_NUMBER does not

Today we learned:
    Joins (most important)
    Subqueries
    CTE
    Window functions

These are heavily used in:
    Data Analysis
    Backend development
    Data Engineering

Next session we will learn:
    Stored Procedures
    Cursor queries
    Procedural SQL

Which is important for real-world ETL systems    