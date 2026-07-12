Data Warehousing Concepts

Till now we learned:
    SQL
    Data Modeling
    Optimization

    If a company has 10 years of data, where will it store for analysis ?
    Data Warehouse

SQL - How to query data
Data Modeling - How to design tables
Optimization - How to improve performance

Part 1: What is a Data Warehouse?
Imagine an E-Commerce Company

Every day customers place orders.

Example:

Order ID	Customer	Product	Amount	Date
1001	Rahul	Laptop	60000	Today
1002	Priya	Mouse	500	Today

The operational database keeps these transactions.

After several years:

Millions of customers
Millions of orders
Huge amount of historical data

Management asks questions like:

How much did we sell in the last 5 years?
Which products perform best?
Which city generates maximum revenue?
What are monthly trends?

These questions are difficult to run on the operational system.

Therefore companies create a separate system called a Data Warehouse.

What is Data Warehouse ?
    A Data Warehouse is:
        A system used to store large historical data
        Used for analysis and reporting, Dashboards, Business Intelligence
        It is not designed for day-to-day transactions.

    Think of:
        OLTP system = current data (orders today)
            Imagine a supermarket.
                Cash Counter

                Handles:

                Today's purchases
                Billing customers
                Processing payments

                This is:

                OLTP System
        Data Warehouse = all past data (last 5 to 10 years)

    Do we use DW for transactions or analysis ?
    Analysis


Part 2: OLAP Systems
    Data Warehouse uses:
        OLAP (online analytical processing)

        Designed for complex queries
        Used for reports, dashboards
    
        Example:
            Total sales in last 5 years
            Top customers
            Monthly trends
        
    OLTP vs OLAP
        OLTP                OLAP
        Transactions        Analysis
        current             Historical
        Simple Q            Complex

        Which system is faster for reporting ?
        OLAP

OLTP vs Data Warehouse
    Suppose Amazon receives orders.

    OLTP Database

        Stores:

            Order ID	    Product	Amount
            101	    Phone	30000

        Purpose:

            Process transactions quickly.

        Examples:
            Place order
            Update inventory
            Make payment
            Cancel order


    Data Warehouse
        Stores:
        Year	Total Sales
        2022	5 Crore
        2023	8 Crore
        2024	12 Crore

        Purpose:
            Analyze business performance.

    What is OLAP?

OLAP stands for:
    Online Analytical Processing.
    Data Warehouses use OLAP systems.
    These systems are optimized for:
        Large scans
        Aggregations
        Reporting
        Historical analysis
        Complex SQL queries


    Example 1
        What is the total sales amount for the last 5 years?
        SQL:
        SELECT SUM(amount)
        FROM sales
        WHERE order_date >= '2021-01-01';

        Who are the top 10 customers?
        SELECT customer_id,
            SUM(amount) total_sales
        FROM sales
        GROUP BY customer_id
        ORDER BY total_sales DESC
        LIMIT 10;



Part 3: Fact and Dimension Modeling
    This is the heart of data warehouse design

    Fact Table: Stores numbers
    Dimension Table: Stores descriptive data

    Fact = measurable data
    Dimension = descriptive data

    E-commerce: 
        Fact -> Sales
            Sales Fact Table
            Sale ID	Customer Key	Product Key	Time Key	Amount	Quantity
            1	    101	            201	        301	        50000	1
            2	    102	            205	        302	        1500	2

        Dimension -> customer, product, time
            Customer Key	Customer Name	City
            101	            Rahul	        Pune
            102	            Priya	        Mumbai

    Is amount fact or dimension.
        Fact


Part 4: SCD (Slowly Changing Dimensions)
    SCD -> Slowly Changing Dimensions

    Customer changes city:
        Old data lost
        We need history


    Types of SCD
        SCD Type 1 (Overwirte)
            Customer
                Rahul           Pune

            Change -> Mumbai
                Pune is lost

            Note: When history is not required
        
        SCD Type 2
            Keep history

                Rahul Pune   2022  2024
                Rahul Mumbai 2024  NULL

            New row added
            History is preserved


        SCD Type 3
            Store previouse value in same row

            Rahul    Mumbai     Pune

            Only limited history


        Which SCD type is most used ?
            Type 2

        
Task 1 - Identify Tables
    Given:
        Sales
        Customer
        Product
    
    Identify:
        Fact table
        Dimension tables


Task 2 - SCD Type 1
    UPDATE  customers
    SET city = 'Mumbai'
    WHERE customer)id = 1;

Task 3 - SCD Type 2
    Insert new row instead of update

What is DW ?
OLTP vs OLAP ?
Fact vs Dimension ?
What is SCD ?
Most used SCD Type ?

We learned:
    Data Warehouse basics
    OLAP systems
    Fact and Dimension modeling
    SCD types

This is important for:
    Data Engineers
    Data Analysts
    Data warehouse roles


Tasks
    Task 1 – Identify Tables
        Given:
            Sales
            Customer
            Product

        Identify:
            Fact Table

        Answer:
            Sales

        Because it contains measurable values like amount and quantity.
        Dimension Tables

        Answer:
            Customer
            Product

        Because they describe the facts.

    Task 2 – SCD Type 1
        Update customer city:
            UPDATE customers
            SET city = 'Mumbai'
            WHERE customer_id = 1;

        Result:
            Old city is lost.

    Task 3 – SCD Type 2
        Instead of update:

            UPDATE customer_dimension
            SET end_date = CURRENT_DATE
            WHERE customer_id = 1
            AND end_date IS NULL;

            INSERT INTO customer_dimension
            (
                customer_id,
                customer_name,
                city,
                start_date,
                end_date
            )
            VALUES
            (
                1,
                'Rahul',
                'Mumbai',
                CURRENT_DATE,
                NULL
            );

        Result:
            History is preserved.

Quick Revision
    What is a Data Warehouse?
        A system used to store large historical data for analysis and reporting.

    OLTP vs OLAP?
        OLTP → Transactions and current data.
        OLAP → Analysis and historical data.

    Fact vs Dimension?
        Fact → Measurable numeric data.
        Dimension → Descriptive business data.

    What is SCD?
        Techniques used to manage changes in dimension data over time.

    Most Used SCD Type?
        SCD Type 2.

Why is this Important?
    Data Warehousing concepts are fundamental for careers such as:
        Data Engineer
        Data Analyst
        BI Developer
        ETL Developer
        Data Warehouse Engineer
        Analytics Engineer


