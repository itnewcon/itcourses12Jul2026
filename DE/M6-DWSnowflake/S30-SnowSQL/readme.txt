Snowflake SQL

In the last session we learned:
    Snowflake Architecture
    Virtual Warehouse
    Micro-partitions

Now today we will learn:
    Hot to write queries in Snowflake 

    Is Snowflake SQL completely new ?
    NO - it is very similar to standard SQL, but with powerful features.

Part 1 - Snowflake SQL Syntax
    Snowflake SQL is:
        Almost same as normal SQL
        But optimized for cloud

    CREATE TABLE customers(
        id INT,
        name STRING,
        city STRING
    );


    Insert Data
        INSERT INTO customers VALUES
        (1, 'Rahul','Pune'),
        (2,'Amit','Mumbai');

    Select Data
        SELECT * FROM customers;

    Key Difference
        Uses STRING instead of VARCHAR
        Works on cloud storage

    is Snowflake SQL difficult ? NO

Part 2 : Time Travel
    This is one of the most powerful features: Time Travel

    What is TIme Travel ?
        Access old data
        Restore deleted data

    Scenario:
        You deleted data accidently
        Can you get it back ?

        YES - using time travel

    SELECT * FROM customers
    AT (TIMESTAMP => '2025-01-01 10:00:00')
    

    SELECT * FROM customers
    BEFORE (STATEMENT => 'query_id' );

    Use Cases
        Recover deleted data
        Audit changes
        Debug issues

    Is Time Travel possible in normal SQL ?
    NO

HOW TO RUN SNOWFLAKE SQL

    STEP 1: Create Free Snowflake Account
        Go to https://signup.snowflake.com
        Sign up with email
        Choose:
            Edition: Standard (Free Trial)
            Cloud: AWS (default is fine)
        Verify email     

    STEP 2: Login to Snowflake
        After login, you’ll see:
        Snowflake Web UI (Snowsight)
        This is where you run queries.

    STEP 3: Open Worksheet
        Click Worksheets
        Click + Create Worksheet
        Select a Warehouse (important)

    STEP 4: Start Warehouse (VERY IMPORTANT)
        If queries don’t run, usually this is the reason.
        Select warehouse (e.g., COMPUTE_WH)
        Click Start    

    STEP 5: Run Your First Query
        Copy this from your script

        CREATE TABLE customers(
            id INT,
            name STRING,
            city STRING
        );

        Click Run

    STEP 6: Insert Data
        INSERT INTO customers VALUES
        (1,'Rahul','Pune'),
        (2,'Amit','Mumbai');

        Click Run

    STEP 7: View Data
        SELECT * FROM customers;

        You should now see output    





Part 3 : Zero - Copy Cloning
    Another powerful feature:
        Zero-Copy Cloning

    What is Cloning ?
        Create copy of table/database
    
    Tradinal Way:
        Copy full data -> Slow + Expensive

    Snowflake Way:
        No data copy
        Only metadata copy

    Clone created instantly
    Uses same storage

        CREATE TABLE customers_clone CLONE customers;

    Benefits
        Instant cloning
        No extra storage cost
        Useful for testing
    
    Developer wants to test:
        Instead of changing original data
        Create clone and test safely

    Does cloning duplicate data physically ? NO

Task 1
Create table and insert data    

Task 2
Delete data and recover using Time Travel

Task 3
Create clone table


Q1
What is Snowflake SQL?
    Cloud-based SQL

Q2
What is Time Travel?
    Access historical data

Q3
What is Zero-copy cloning?
    Clone without duplicating data

Q4
Difference between copy and clone?
    Copy = full data
    Clone = metadata

Q5
Why Snowflake SQL is powerful?
    Cloud + advanced features

We learned:
    Snowflake SQL basics
    Time Travel
    Zero-copy cloning

These features make Snowflake:
    Powerful
    Flexible
    Industry-ready











