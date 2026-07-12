Today is a very important session because:
    We will apply everything we learned so far.

    This is how interviews and real jobs work:

    Nobody asks only theory
        They give problems and expect solutions

    So today we solve:
        > Business problems
        > Real interview questions
        > Optimization scenarios

PART 1: CASE STUDY SETUP
    Let’s take a real-world example:

    > E-commerce system like
        Amazon or
        Flipkart

     We have 3 tables:

    Tables
        Customers
            CREATE TABLE customers(
                customer_id INT,
                name VARCHAR(50),
                city VARCHAR(50)
            );

        Orders
                CREATE TABLE orders(
                    order_id INT,
                    customer_id INT,
                    amount INT,
                    order_date DATE
                );

        Products
                CREATE TABLE products(
                    product_id INT,
                    product_name VARCHAR(50)
                );
        
    > Which table is fact table? orders


PART 2: BUSINESS QUERIES
    Now let’s solve real business questions.

    Q1: Total Revenue
            SELECT SUM(amount) AS total_revenue
            FROM orders;
       
            Sum of all orders

    Q2: Top Customers
        SELECT customer_id, SUM(amount) AS total
        FROM orders
        GROUP BY customer_id
        ORDER BY total DESC;

    Q3: Orders per City
        SELECT c.city, COUNT(o.order_id)
        FROM orders o
        JOIN customers c
        ON o.customer_id = c.customer_id
        GROUP BY c.city;

    Q4: Average Order Value
        SELECT AVG(amount) FROM orders;

    Which function used for average?


PART 3: INTERVIEW-LEVEL QUESTIONS
    These are commonly asked in interviews.

    Q1: Find Top 3 Customers
        SELECT customer_id, SUM(amount) total
        FROM orders
        GROUP BY customer_id
        ORDER BY total DESC
        LIMIT 3;

    Q2: Find Duplicate Records
        SELECT customer_id, COUNT(*)
        FROM orders
        GROUP BY customer_id
        HAVING COUNT(*) > 1;

    Q3: Second Highest Salary / Order
        SELECT MAX(amount)
        FROM orders
        WHERE amount < (SELECT MAX(amount) FROM orders);

    Q4: Running Total (Window Function)
        SELECT order_id, amount,
        SUM(amount) OVER (ORDER BY order_id) AS running_total
        FROM orders;

    Q5: Rank Customers
        SELECT customer_id,
        SUM(amount) AS total,
        RANK() OVER (ORDER BY SUM(amount) DESC) AS rank
        FROM orders
        GROUP BY customer_id;

    Difference between RANK and ROW_NUMBER?


PART 4: OPTIMIZATION SCENARIOS

    Now let’s optimize queries like real engineers.

    Problem
        Slow query:
            SELECT * FROM orders WHERE amount > 500;
    Optimized
        CREATE INDEX idx_amount ON orders(amount);

        Index improves speed

    Another Optimization
        Bad:
            SELECT * FROM orders;

        Good:
            SELECT order_id, amount FROM orders;

    Why avoid SELECT *?

PART 5: HANDS-ON PRACTICE
    Tasks
        Task 1
            Find total revenue

        Task 2
            Find top 5 customers

        Task 3
            Find city with highest sales

        Task 4
            Find duplicate customers

        Task 5
            Rank orders    

PART 6: RAPID INTERVIEW ROUND
    Q1
    Difference JOIN vs UNION?
        > JOIN = combine columns
        > UNION = combine rows

    Q2
    Primary Key vs Unique?
        > PK = unique + not null

    Q3
    Index advantage?
        > Faster query

    Q4
    GROUP BY vs WINDOW?
        > GROUP BY reduces rows
        > WINDOW keeps rows

    Q5
    What is normalization?
        > Remove redundancy            

Today we completed:
    Real-world case study
    Business queries
    Interview questions
    Query optimization

Now you are ready to:

    Solve SQL problems
    Attend interviews
    Work on real projects

This completes Module 2: SQL & Relational Databases        