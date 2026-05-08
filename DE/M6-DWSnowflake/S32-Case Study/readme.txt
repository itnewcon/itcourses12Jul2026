Snowflake Case Study – End-to-End Data Pipeline

Welcome to one of the most important sessions in Snowflake.

we'll build a complete real-world data pipeline—from loading raw data into Snowflake, 
transforming it into  business-ready information, and finally optimizing query performance.

This session ties together everything you've learned so far.

Learning Objectives
    By the end of this session, you will be able to:
        Load data into Snowflake
        Transform raw data using SQL
        Create analytical tables
        Optimize query performance
        Apply real-world best practices

Business Scenario
    Imagine you're working for an e-commerce company
    The company receives daily sales data containing:
        Order details
        Customer information
        Product details
        Sales amount

    Your task is to:
        Load raw sales data
        Clean and transform it
        Generate business reports
        Optimize performance
    
Architecture Flow
    CSV File
        ↓
    Snowflake Stage
        ↓
    Raw Table
        ↓
    Transformed Table
        ↓
    Analytics Queries    

Step 1: Create Database and Schema
    CREATE DATABASE ECOMMERCE_DB;

    USE DATABASE ECOMMERCE_DB;

    CREATE SCHEMA SALES;

    USE SCHEMA SALES;

Step 2: Create Warehouse
    CREATE WAREHOUSE COMPUTE_WH
    WITH
        WAREHOUSE_SIZE = 'XSMALL'
        AUTO_SUSPEND = 60
        AUTO_RESUME = TRUE;    

Step 3: Create Raw Table
    CREATE OR REPLACE TABLE RAW_SALES (
        ORDER_ID NUMBER,
        CUSTOMER_NAME STRING,
        PRODUCT_NAME STRING,
        CATEGORY STRING,
        QUANTITY NUMBER,
        PRICE NUMBER(10,2),
        ORDER_DATE DATE
    );    

Step 4: Load Sample Data
    INSERT INTO RAW_SALES VALUES
    (1,'Rahul','Laptop','Electronics',1,55000,'2026-04-01'),
    (2,'Priya','Mobile','Electronics',2,25000,'2026-04-02'),
    (3,'Amit','Shoes','Fashion',3,3000,'2026-04-03'),
    (4,'Neha','Watch','Accessories',1,8000,'2026-04-04'),
    (5,'Rohan','Headphones','Electronics',2,5000,'2026-04-05');        

Step 5: Verify Loaded Data
    SELECT * FROM RAW_SALES;

Step 6: Transform Data

    Let's calculate total sales amount.

    CREATE OR REPLACE TABLE SALES_FACT AS
    SELECT
        ORDER_ID,
        CUSTOMER_NAME,
        PRODUCT_NAME,
        CATEGORY,
        QUANTITY,
        PRICE,
        QUANTITY * PRICE AS TOTAL_AMOUNT,
        ORDER_DATE
    FROM RAW_SALES;

Step 7: Validate Transformation
    SELECT * FROM SALES_FACT;


Step 8: Business Analysis Queries
    Total Revenue
        SELECT SUM(TOTAL_AMOUNT) AS TOTAL_REVENUE
        FROM SALES_FACT;

    Revenue by Category
        SELECT
            CATEGORY,
            SUM(TOTAL_AMOUNT) AS REVENUE
        FROM SALES_FACT
        GROUP BY CATEGORY
        ORDER BY REVENUE DESC;        

    Top Selling Products
        SELECT
            PRODUCT_NAME,
            SUM(QUANTITY) AS TOTAL_SOLD
        FROM SALES_FACT
        GROUP BY PRODUCT_NAME
        ORDER BY TOTAL_SOLD DESC;

Step 9: Query Optimization

    Before optimization:

    SELECT *
    FROM SALES_FACT
    WHERE CATEGORY = 'Electronics';        

Step 10: Create Clustering Key
    ALTER TABLE SALES_FACT
    CLUSTER BY (CATEGORY);

    Why?
        Improves filtering performance
        Reduces scan cost
        Faster execution

Step 12: Cost Optimization
    Best practices:

        Use small warehouses for development
        Auto suspend idle warehouses
        Avoid unnecessary large warehouses
        
        ALTER WAREHOUSE COMPUTE_WH
        SET AUTO_SUSPEND = 60;

CREATE OR REPLACE TASK DAILY_LOAD_TASK
    WAREHOUSE = COMPUTE_WH
    SCHEDULE = 'USING CRON 0 2 * * * UTC'
    AS
    INSERT INTO SALES_FACT
    SELECT
        ORDER_ID,
        CUSTOMER_NAME,
        PRODUCT_NAME,
        CATEGORY,
        QUANTITY,
        PRICE,
        QUANTITY * PRICE,
        ORDER_DATE
    FROM RAW_SALES;        


Complete Workflow Summary
    1. Load raw data
    2. Validate data
    3. Transform business logic
    4. Create analytical tables
    5. Run reports
    6. Optimize queries
    7. Automate pipeline    


Interview Questions
    Q1: Why use Snowflake for data warehousing?
    Separate compute and storage
    High scalability
    Automatic optimization
    
    Q2: What is clustering?
    Organizing data for faster filtering and scanning.
    
    Q3: How does Snowflake optimize performance?
    Micro-partitions
    Result cache
    Query pruning
    
    Q4: What is zero-copy cloning?
    Instant copy without duplicating storage.

Hands-On Exercise
    Create a new table for customer analytics:

        CREATE OR REPLACE TABLE CUSTOMER_SALES AS
        SELECT
            CUSTOMER_NAME,
            COUNT(*) AS TOTAL_ORDERS,
            SUM(TOTAL_AMOUNT) AS TOTAL_SPENT
        FROM SALES_FACT
        GROUP BY CUSTOMER_NAME;

        Expected Output
            CUSTOMER_NAME	TOTAL_ORDERS	TOTAL_SPENT

Mini Project Challenge
    Build a dashboard query showing:
    Monthly revenue
    Top category
    Best customer

Key Takeaways
    Snowflake simplifies data warehousing.
    Performance tuning is crucial.
    Cost optimization saves money.
    Automation makes pipelines production-ready.

Final Thought
    This session simulates exactly what Data Engineers do in real companies:

        Ingest data
        Transform data
        Optimize performance
        Deliver insights
