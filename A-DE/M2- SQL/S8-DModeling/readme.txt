Data Modeling

TIll now we learned:
    SQL Queries
    Optimization

But today we learn something very important for designing databases:
    Data Modeling

    If data is not designed properly, can SQL queries perform well ?
    No - even best queries fail on bad design.

    So today we learn how to design data like professionals

Part 1 - What is Data Modeling ?
    Structuring data in tables in the best way possible
    Think like building a house
    Bad design = problems later
    Strong design = strong system

    Where have you seen structured data?
        banking, apps, school systems

Part 2 - NORMALIZATION vs DENORMALIZATION
    Normalization:
        Remove duplicate data
        Improve data consistency

        Without Normalization
            OrderID	CustomerName	City
            1	    Rahul	        Pune
            2	    Rahul	        Pune                                    

            Data repeated
        
        With Normalization
            No duplication

            Saves storage
            Avoids errors

    Denormalization
        Opposite of normalization
        Duplicate data for faster reads

    When to Use?
        Normalization	Denormalization
        OLTP systems	OLAP systems
        Data accuracy	Fast queries

    Which is faster: normalized or denormalized? denormalized


PART 3: OLTP vs OLAP    
    Now very important concept: OLTP vs OLAP

    OLTP (Online Transaction Processing)
        Daily operations
        Insert/update/delete

        Example:
            Banking system        
            Order placement

    OLAP (Online Analytical Processing)
        Analysis & reporting
        Complex queries

        Example
            Sales reports
            Business dashboards

        Comparison
            Feature	    OLTP	        OLAP
            Purpose	    Transactions	Analytics
            Speed	    Fast inserts	Fast queries
            Data	    Current	        Historical

        Which system is used for reports? OLAP

PART 4: STAR & SNOWFLAKE SCHEMA        

These are used in data warehouses.
    Star Schema
        One central table + multiple dimension tables
            Example
                Customers
                    |
        Products — Sales — Time
                    |
                Location

        
        Simple, Fast Queries, Easy to Understand.


    Snowflake Schema
        More normalized version of star
            Example
                Products → Category → Department                    

            More tables
            Less redundancy
            Slightly complex

        Comparison
            Star	        Snowflake
            Simple	        Complex
            Faster	        Slightly slower
            Less tables	    More tables

        Which is easier to understand? Star Schema


PART 5: FACT & DIMENSION TABLES
    This is the core of data warehouse design
    Fact Table:
        Stores numeric data (metrics)
        customer_id  order_id  amount
        1            101       2000
        2            201       3000


    DIMENSION Table:
        Stores descriptive data
        customer_id  customer_name email            mobilenumer
                1    abcd           abc@gmail.com   93823


    Fact = numbers
    Dimension=descriptive

    E-commerce:
        Fact → sales  [ product-id: 1,  amount:50000 ]
        Dimension → customer, product  [ 1  laptop   hp   model  configuration ]

        Is amount fact or dimension? Fact

Hands-On
Task: Design E-commerce DB
    create database ecom

    Step 1 — Create Tables
        CREATE TABLE customers(
            customer_id INT PRIMARY KEY AUTO_INCREMENT,
            name VARCHAR(50),
            city VARCHAR(50)
        );

        CREATE TABLE products(
            product_id INT PRIMARY KEY AUTO_INCREMENT,
            product_name VARCHAR(50)
        );

        CREATE TABLE sales(
            sale_id INT,
            customer_id INT,
            product_id INT,
            amount INT
        );

        Identify:
            Fact table
            Dimension tables


INTERVIEW QUESTIONS
    Q1
    What is normalization?
    Removing redundancy

    Q2
    Normalization vs Denormalization?
    Accuracy vs Performance

    Q3
    OLTP vs OLAP?
    Transactions vs Analytics

    Q4
    What is Star Schema?
    Central fact + dimensions

    Q5
    Fact vs Dimension?
    Numbers vs descriptive data    

Today we learned:
    Data modeling basics
    Normalization vs Denormalization
    OLTP vs OLAP
    Star & Snowflake schema
    Fact & Dimension tables

This is very important for:
    Data Engineers
    Data Analysts
    Data Warehouse design