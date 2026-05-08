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

    Always gives unique number (no ties)

    name	row_num
    Priya	1
    Neha	2
    Amit	3
    Rahul	4

    Always gives unique number (no ties)


3. PARTITION by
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

    Group By vs Window Function
        GROUP BY

            Combines rows
            Gives summary (SUM, COUNT)
            Fewer rows

        WINDOW FUNCTION

            Keeps all rows
            Adds extra calculation column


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