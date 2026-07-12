

SQL Joins

Learning Goal:
    Understand why joins are required
    Combine data from multiple tables
    Use INNER JOIN
    Use LEFT JOIN
    Use RIGHT JOIN
    Use FULL JOIN
    Analyze relationships between tables
    Build real-world reporting queries used in Data Engineering

In previous session:
    ✔ SELECT
    ✔ WHERE
    ✔ ORDER BY
    ✔ GROUP BY
    ✔ HAVING
    ✔ Student Database

Today we learn one of the most important SQL concepts:
SQL Joins


Part 1 — Why Do We Need Joins?
    In real projects, data is rarely stored in one table.

    Customer information may be stored in:
        customers

    Order information may be stored in:
        orders

    To generate reports, we need data from both tables.
        This is where JOINs are used.


E-Commerce Application

    Customer Table
        Customer details

    Orders Table
        Purchase details

    Payment Table
        Payment information

    Product Table
        Product details

    To create business reports, these tables must be combined.


Part 2 — Sample Database
    We will use two tables:
        customers
        orders

Customers Table
    customer_id	customer_name	city
    101	        Rahul	        Pune
    102	        Amit	        Mumbai
    103	        Neha	        Delhi
    104	        Priya	        Chennai
    105	        Ravi	        Hyderabad

Orders Table
    order_id	customer_id	amount
    1	        101	        5000
    2	        102	        7000
    3	        101	        3000
    4	        103	        9000


Part 3 — INNER JOIN
    Returns only matching records from both tables.

    SELECT columns

    FROM table1

    INNER JOIN table2

    ON table1.column = table2.column;



    SELECT c.customer_name,  o.order_id,  o.amount
    FROM customers c
    INNER JOIN orders o
    ON c.customer_id = o.customer_id;


Output

    Rahul | 1 | 5000

    Amit | 2 | 7000

    Rahul | 3 | 3000

    Neha | 4 | 9000


Hands-On 1

    Write query:
    Display:
        Customer Name
        Order ID
        Order Amount

Part 4 — LEFT JOIN
    Returns:
        ALL records from LEFT table
        RED YELLOW PINK BLACK GREEN

    AND
        Matching records from RIGHT table   
        ORANGE PINK RED WHITE

     
     RED        RED
     YELLOW     NULL
     PINK       PINK
     BLACK      NULL
     GREEN      NULL


    SELECT columns
    FROM table1
    LEFT JOIN table2
    ON table1.column = table2.column;

Example:
    SELECT c.customer_name, o.order_id, o.amount
    FROM customers c
    LEFT JOIN orders o
    ON c.customer_id = o.customer_id;




Part 5 — RIGHT JOIN
    Definition
    Returns:
        ALL records from RIGHT table
        AND
        Matching records from LEFT table

    Syntax
        SELECT columns
        FROM table1
        RIGHT JOIN table2
        ON table1.column = table2.column;

    Example
        SELECT c.customer_name,  o.order_id, o.amount
        FROM customers c
        RIGHT JOIN orders o
        ON c.customer_id = o.customer_id;

    Output
        Rahul | 1 | 5000
        Amit | 2 | 7000
        Rahul | 3 | 3000
        Neha | 4 | 9000

    Explanation
        All order records are returned.
        If an order exists without matching customer, customer columns become NULL.

Hands-On 3

Display all orders even if customer information is missing.


Part 6 — FULL JOIN
    Definition

    Returns:
    ALL records from both tables.

    Syntax

        SELECT columns

        FROM table1

        FULL JOIN table2

        ON table1.column = table2.column;

    Example
        SELECT
        c.customer_name,
        o.order_id,
        o.amount

        FROM customers c

        FULL JOIN orders o

        ON c.customer_id = o.customer_id;

    Output

        Rahul | 1 | 5000

        Rahul | 3 | 3000

        Amit | 2 | 7000

        Neha | 4 | 9000

        Priya | NULL | NULL

        Ravi | NULL | NULL


    Customers
    A B C D E

    Orders
    A B C

    FULL JOIN
    A B C D E

    Everything from both tables.

Part 7 — Join with Aggregation
    Find total order amount per customer.
        SELECT
        c.customer_name,
        SUM(o.amount) AS total_amount
        FROM customers c
        INNER JOIN orders o
        ON c.customer_id = o.customer_id
        GROUP BY c.customer_name;

    Output
        Rahul | 8000
        Amit | 7000
        Neha | 9000

Hands-On Project
Customer and Orders Join Project

Step 1 — Create Customers Table

CREATE TABLE customers (

customer_id INT,

customer_name VARCHAR(50),

city VARCHAR(50)

);

Insert Data

INSERT INTO customers VALUES

(101,'Rahul','Pune'),

(102,'Amit','Mumbai'),

(103,'Neha','Delhi'),

(104,'Priya','Chennai'),

(105,'Ravi','Hyderabad');

Step 2 — Create Orders Table

CREATE TABLE orders (

order_id INT,

customer_id INT,

amount INT

);

Insert Data

INSERT INTO orders VALUES

(1,101,5000),

(2,102,7000),

(3,101,3000),

(4,103,9000);

Step 3 — Practice Queries

Query 1

Display customer names and order amounts.

Query 2

Display customers without orders.

Query 3

Display total orders per customer.

Query 4

Display highest spending customer.

Solution:

SELECT
c.customer_name,
SUM(o.amount) AS total_spent

FROM customers c

INNER JOIN orders o

ON c.customer_id = o.customer_id

GROUP BY c.customer_name

ORDER BY total_spent DESC;

Mini Assignments

Assignment 1

Create:

employees table

departments table

Perform:

Inner Join
Left Join
Right Join

Assignment 2

Find employees without departments.

Assignment 3

Find department-wise employee count.

