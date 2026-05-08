Data Warehousing Concepts

Till now we learned:
    SQL
    Data Modeling
    Optimization

    If a company has 10 years of data, where will it store for analysis ?
    Data Warehouse

What is Data Warehouse ?
    A Data Warehouse is:
        A system used to store large historical data
        Used for analysis and reporting

    Think of:
        OLTP system = current data (orders today)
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

Part 3: Fact and Dimension Modeling
    This is the heart of data warehouse design

    Fact Table: Stores numbers
    Dimension Table: Stores descriptive data

    Fact = measurable data
    Dimension = descriptive data

    E-commerce: 
        Fact -> Sales
        Dimension -> customer, product, time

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

            When history is not required
        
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

    




