SQL Aggregations

Till now we learned how to select data, filter data, join tables, and use Subqueries

But in real companies, managers don't want raw data.

They want answers like:

    What is total sales?

    What is average order value ?

    Which city generates the highest revenue ?

    Who are our top customers ?

This is where SQL Aggregations become powerful.

Learning Objectives:
    Use aggregate functions (SUM, COUNT, AVG, MIN, MAX)
    Use GROUP BY effectively
    Use HAVING for filtering groups
    Solve business problems using SQL
    Analyze real-world case studies

Core Aggregation Functions
    | Function | Meaning           |
    | -------- | ----------------- |
    | SUM()    | Total             |
    | COUNT()  | Number of records |
    | AVG()    | Average, mean     |
    | MAX()    | Highest value     |
    | MIN()    | Lowest value      |

    Aggregation means summarizing data

E-Commerce Company

Customers:
    | customer_id | name  | city   |
    | ----------- | ----- | ------ |
    | 1           | Ravi  | Pune   |
    | 2           | Neha  | Mumbai |
    | 3           | Aman  | Delhi  |
    | 4           | Priya | Pune   |


Orders:
    | order_id | customer_id | order_date | amount |
    | -------- | ----------- | ---------- | ------ |
    | 101      | 1           | 2024-01-01 | 5000   |
    | 102      | 1           | 2024-01-10 | 3000   |
    | 103      | 2           | 2024-01-05 | 7000   |
    | 104      | 3           | 2024-01-08 | 2000   |
    | 105      | 4           | 2024-01-12 | 9000   | 

Total revenue
    SELECT SUM(amount) AS total_revenue
    FROM orders;

    How much total money did the company earn ?

Total Orders
    SELECT COUNT(order_id) AS total_orders
    FROM ORDERS

Average Order Value

GROUP BY – The Heart of Analytics
    revenue per customer
        SELECT customer_id, SUM(amount) AS total_spent  
        FROM orders
        GROUP BY customer_id

    Revenue Per City (JOIN + GROUP BY)
        SELECT c.city, SUM(o.amount) AS total_revenue
        FROM orders o
        JOIN customers c
        ON o.customer_id = c.customer_id
        GROUP BY c.city;

    This is exactly how business reports are generated.


Having Filter Aggregated Data

    Customers Who Spent More Than 5000
        SELECT customer_id, SUM(amount) AS total_spent
        FROM orders
        GROUP BY customer_id
        HAVING SUM(amount) > 5000;

Business Questions
Who is the highest spending customer?
    SELECT customer_id, SUM(amount) AS total_spent
    FROM orders
    GROUP BY customer_id
    ORDER BY total_spent DESC
    LIMIT 1;


    Answer: Customer 4 (9000)

Which city generates highest revenue?
    SELECT c.city, SUM(o.amount) AS total_revenue
    FROM orders o
    JOIN customers c
    ON o.customer_id = c.customer_id
    GROUP BY c.city
    ORDER BY total_revenue DESC
    LIMIT 1;

What is the lowest order value?
    SELECT MIN(amount)
    FROM orders;

Advanced Aggregation Example
    Monthly Sales
        SELECT MONTH(order_date) AS month,
            SUM(amount) AS monthly_revenue
        FROM orders
        GROUP BY MONTH(order_date);


        “This is used in dashboard creation.”
