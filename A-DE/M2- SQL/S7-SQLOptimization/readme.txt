SQL Optimization

Till now, we learned:
    Writing SQL queries
    Joins, subqueries
    Stored procedures

PART 1: WHAT IS SQL OPTIMIZATION?
    SQL Optimization means:
        Writing queries that run fast and efficiently

    Bad query:
        SELECT * 
        FROM orders;

    Good query:
        SELECT order_id, amount 
        FROM orders 
        WHERE amount > 500;

    Avoid unnecessary data
    Filter early
    Use indexes


    Why SELECT * is bad?
    more data, slow

Part 2: Indexing
    Index is like table of contents in a book.

    Without Index
        Database scans entire table

    With Index
        Directly jumps to data
    
    Create index
        CREATE INDEX idx_name ON students(name);

    Speeds up SELECT queries
    Works on columns

    Index increases:
        insert time
        storage

    Should we create index on every column? NO
        Index improves read, not always write

Part Query Execution Plan
    Execution plan shows:
        How database executes your query internally

        SELECT * 
        FROM orders 
        WHERE amount > 500;    

        Full Table Scan is slow
        Index Scan Fast

Part 4: Partition Pruning
    Partition means:
        SPlitting large table into smaller parts

    
    Orders table divided by:
        Year
        Month
    
    orders_2023
    orders_2024

    Partition Pruning
        Database reads only required partition

        SELECT * 
        FROM orders 
        WHERE year = 2024;

    Faster queries
    Less data scan

Part 5: Performance Tunning
    Let's combine everything for Optimization

    AVOID select *
    Use where clause early
    Use index

    Avoid unnecessary joins

    Use limit
        SELECT * 
        FROM orders 
        LIMIT 10;

    Use proper data types

        