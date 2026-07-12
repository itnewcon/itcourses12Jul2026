SQL MINI PROJECT: E-COMMERCE SYSTEME

PROJECT OBJECTIVE
    Build a system to manage:
        > Customers
        > Products
        > Orders
        > Sales Analytics

STEP 1: Create Database
    CREATE DATABASE EcommerceDB;
    USE EcommerceDB;

STEP 2: Create Tables
    Customers (Dimension Table)
        CREATE TABLE customers(
            customer_id INT PRIMARY KEY AUTO_INCREMENT,
            name VARCHAR(50),
            city VARCHAR(50),
            email VARCHAR(100)
        );

    Products (Dimension Table)
        CREATE TABLE products(
            product_id INT PRIMARY KEY AUTO_INCREMENT,
            product_name VARCHAR(50),
            category VARCHAR(50),
            price INT
        );

    Orders (Fact Table)
        CREATE TABLE orders(
            order_id INT PRIMARY KEY AUTO_INCREMENT,
            customer_id INT,
            order_date DATE,
            FOREIGN KEY (customer_id) REFERENCES customers(customer_id)
        );

    Order Items (Fact Table)
        CREATE TABLE order_items(
            order_item_id INT PRIMARY KEY,
            order_id INT,
            product_id INT,
            quantity INT,
            total_amount INT,
            FOREIGN KEY (order_id) REFERENCES orders(order_id),
            FOREIGN KEY (product_id) REFERENCES products(product_id)
        );

        SELECT o.order_id, p.product_name, oi.quantity
        FROM order_items oi
        JOIN orders o ON oi.order_id = o.order_id
        JOIN products p ON oi.product_id = p.product_id;

STEP 3: Insert Sample Data
    Customers
        INSERT INTO customers VALUES
        (1,'Rahul','Pune','rahul@gmail.com'),
        (2,'Amit','Mumbai','amit@gmail.com'),
        (3,'Neha','Delhi','neha@gmail.com');

    Products
        INSERT INTO products VALUES
        (101,'Laptop','Electronics',50000),
        (102,'Phone','Electronics',20000),
        (103,'Shoes','Fashion',3000);

    Orders
        INSERT INTO orders VALUES
        (1,1,'2024-01-01'),
        (2,2,'2024-01-02'),
        (3,1,'2024-01-03');

    Order Items
        INSERT INTO order_items VALUES
        (1,1,101,1,50000),
        (2,2,102,2,40000),
        (3,3,103,3,9000);

STEP 4: Basic Queries
    Show All Orders with Customer Name
        SELECT o.order_id, c.name, o.order_date
        FROM orders o
        JOIN customers c
        ON o.customer_id = c.customer_id;

    Show Product Details per Order
        SELECT o.order_id, p.product_name, oi.quantity
        FROM order_items oi
        JOIN orders o ON oi.order_id = o.order_id
        JOIN products p ON oi.product_id = p.product_id;

STEP 5: Business Queries
    Total Revenue
        SELECT SUM(total_amount) AS total_revenue
        FROM order_items;

    Top Customer
        SELECT c.name, SUM(oi.total_amount) AS total_spent
        FROM customers c
        JOIN orders o ON c.customer_id = o.customer_id
        JOIN order_items oi ON o.order_id = oi.order_id

        GROUP BY c.name
        ORDER BY total_spent DESC;

    Top Product
        SELECT p.product_name, SUM(oi.quantity) AS total_sold
        FROM products p
        JOIN order_items oi ON p.product_id = oi.product_id
        GROUP BY p.product_name
        ORDER BY total_sold DESC;

STEP 6: Stored Procedure
    Get High Value Orders
        CREATE PROCEDURE GetHighValueOrders
        AS
        BEGIN
            SELECT * FROM order_items
            WHERE total_amount > 20000;
        END;

        Execute
            EXEC GetHighValueOrders;
STEP 7: Optimization
    Create Index
        CREATE INDEX idx_customer ON orders(customer_id);
        CREATE INDEX idx_product ON order_items(product_id);

STEP 8: Hands-On Tasks (Assignments)
    Task 1
        Find orders placed by Rahul

    Task 2
        Find total sales per city

    Task 3
        Find most expensive product

    Task 4
        Find customers who placed more than 1 order

    Task 5
        Rank customers based on spending

SOLUTIONS
    ✔ Task 1
        SELECT * FROM orders o
        JOIN customers c ON o.customer_id = c.customer_id
        WHERE c.name = 'Rahul';
        
    ✔ Task 2
        SELECT c.city, SUM(oi.total_amount) AS total_sales
        FROM customers c
        JOIN orders o ON c.customer_id = o.customer_id
        JOIN order_items oi ON o.order_id = oi.order_id
        GROUP BY c.city;

    ✔ Task 3
        SELECT TOP 1 product_name, price
        FROM products
        ORDER BY price DESC;

    ✔ Task 4
        SELECT customer_id, COUNT(*)
        FROM orders
        GROUP BY customer_id
        HAVING COUNT(*) > 1;

    ✔ Task 5
        SELECT c.name,
        SUM(oi.total_amount) AS total_spent,
        RANK() OVER (ORDER BY SUM(oi.total_amount) DESC) AS rank
        FROM customers c
        JOIN orders o ON c.customer_id = o.customer_id
        JOIN order_items oi ON o.order_id = oi.order_id
        GROUP BY c.name;

INTERVIEW QUESTIONS
    Q1
    Which is fact table?
    > orders, order_items

    Q2
    Why use normalization?
    > Avoid duplication

    Q3
    How to optimize joins?
    > Use indexes

    Q4
    What is business query?
    > Real-world data question

FINAL OUTCOME
    After this project, you can say:
    > “I built an E-commerce database using SQL with normalized schema, business queries, 
    stored procedures, and optimization techniques.”