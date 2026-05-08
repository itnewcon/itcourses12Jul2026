SQL Joins & Subqueries

We have learned how to fetch data from one table using SQL
But in real companies data never lies in one table

Customer data is in one table, orders in another, payments in another, 
prodcuts somewhere else


So today, we learn how tables talk to each other.

This is where SQL Joins and Subqueries come in.

Learning Objectives
    Understand why joins are required
    Use INNER JOIN, LEFT JOIN, RIGHT JOIN
    Write real business queries
    Understand Subqueries
    Decide when to use JOIN vs Subquery
    Think like a data analyst, not just a SQL coder

Tables in Database - employee database

create database mycompany
use mycompany;

CREATE TABLE customers()

INSERT INTO customers values(), (),

Customers:
INT         VARCHAR(20)
customer_id	name	city
1	        Ravi	Pune
2	        Neha	Mumbai
3	        Manav	Delhi
4	        Rahul	Delhi


CREATE TABLE orders()
INSERT INTO orders values(), (),

Orders Table
INT
order_id	customer_id	amount
101	        1	        5000
102	        1	        3000
103	        2	        7000
104         5           9000

Why JOINS?
    Customers table knows who the customer is
    Orders table knows what they bought

    SQL Join - bring me customer details AND their orders together

INNER JOIN
    “INNER JOIN gives only matching data from both tables.”

    SELECT c.name, o.amount
    FROM customers c
    INNER JOIN ORDERS o
    ON c.customer_id = o.customer_id

Result
name	amount
Ravi	5000
Ravi	3000
Manav	7000

Manav is missing.

LEFT JOIN
    LEFT JOIN gives all records from left table, even if no match exists.
    “Show all customers and their orders (even if they didn’t buy anything)

    SELECT c.name, o.amount
    FROM customers c
    LEFT JOIN orders o
    ON c.customer_id = o.customer_id;

    Result
    name	amount
    Ravi	5000
    Ravi	3000
    Neha	7000
    Manav	NULL
    Rahul	NULL

    This is how companies find inactive customers.    

RIGHT JOIN
    RIGHT JOIN gives all records from right table

    SELECT c.name, o.amount
    FROM customers c
    RIGHT JOIN orders o
    ON c.customer_id = o.customer_id;

    Most companies prefer LEFT JOIN instead of RIGHT JOIN.


Multiple Tables JOIN (Real Business Use Case)

Add Products Table
product_id	product_name
1	        Laptop
2	        Mobile

Orders Table Updated
| order_id | customer_id | product_id | amount |

Customer name, product name, and amount

SELECT c.name, p.product_name, o.amount
FROM orders o
JOIN customers c ON o.customer_id = c.customer_id
JOIN products p ON o.product_id = p.product_id;




