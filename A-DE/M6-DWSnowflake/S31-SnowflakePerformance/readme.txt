We learned,
    Snowflake Architecture
    Snowflake SQL
    Time Travel and Cloning

    But today we learn something important in real jobs:
        Performance Optimization + Cost Control

    If your query takes 10 mins and costs 500 is that okay ?
    NO

    So today we make queries:
        Faster
        Cheaper
        Smarter

Part 1: Query profiling
    Query Profiling means:
        Understanding how your query runs internally

    Which step is slow ?
    Where time is spent ?

    How to check in Snowflake
        Run query
        Go to History tab
        Click query
        Open Query Profile

    See ?
        Execution Time
        Data scanned
        Operations

    Insight ?
        Large scan = slow
        Too many joins = slow

    Find bottleneck => Fix it
        if query scans entire table, is it good ? NO

Part 2: Warehouse Sizing
    Warehouse size = compute power

    Sizes:
        X-Small
        Small
        Medium
        Large
        X-Large

    Small warehouse = slow but cheap
    Large warehouse = fast but costly

    Small Query - X-Small
    Big Data - Large

    You can increase size anytime

    Note: Don't always use large warehouse, Use right size

    If query is slow, what can we increase ?/ warehouse size

Part 3 : Cost Optimization
    Snowflake charges based on:
        Compute usage
        Storage usage

    Goal
        Reduce cost without reducing Performance

    Auto Suspend
        ALTER  WAREHOUSE my_wh
        SET AUTO_SUSPEND = 60;

    Stops warehouse after 60 seconds

    Auto Resume
        ALTER WAREHOUSE my_wh
        SET AUTO_RESUME = TRUE

        Starts automatically when query runs

    Avoid Large Scans
        Bad:
            SELECT * FROM sales;

        Good:
            SELECT amount FROM sales WHERE year = 2025;


    Use Clustering
        organize data for faster queries

    Use Right Warehouse Size
        Don't use Large for small tasks

    The companies Optimize queries to save millions in cloud cost

Practice:
    Task 1:
        Run query and check profile

    Task 2:
        Change warehouse size

    Task 3:
        Enable auto Suspend


    Q1
    What is query profiling?
    Analyze query performance

    Q2
    What affects Snowflake performance?
    Warehouse size + query design

    Q3
    How to reduce cost?
    Auto suspend + optimized queries

    Q4
    Small vs Large warehouse?
    Cost vs performance

    Q5
    Why avoid SELECT *?
    More data scan = more cost


Today we learned:
    Query profiling
    Warehouse sizing
    Cost optimization

This is VERY important for:
    Data Engineers
    Cloud Engineers
    Snowflake Developers
        