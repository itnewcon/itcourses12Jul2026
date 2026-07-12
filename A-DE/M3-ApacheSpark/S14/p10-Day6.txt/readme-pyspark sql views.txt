PySpark SQL
    We are going to learn one of the most important topics in DE - PySpark SQL.

    Till now we were working with PySpark DataFrame API like:
        df.groupBy("city").sum("amount')

    But many people in companies already know SQL
        SELECT city, SUM(amount)
        FROM orders
        GROUP BY city

    PySpark allows both styles
    This is called PySaprk SQL


Learning Objective
    Run SQL queries on PySpark DataFrame
    Create temporary views
    Create Global Temporary views
    Mix SQL + PySPark together
    Solve business queries using SQL

When do companies use PySpark SQL ?
    Many DE come from SQL Background
    analysts already know SQL
    business teams understand SQL easily
    existing ETL systems already use SQL

        df.groupBy("city").sum("amount")

        SELECT city, SUM(amount)
        FROM orders
        GROUP BY city

    PySpark supports this using Views

    So companies use PySpark SQL because:
        Easy to read
        Easy to write
        Easy to maintain
        Easy for teams to collaborate

Real Business Example
    "Suppose company has orders data.
        Management asks:
            Total revenue ?
            Revenue by city ?
            High value orders ?
            Customer order reports ?

        We can solve all this using PySpark SQL."

        

pyspark_sql.py
    # Step 1 - Import SparkSession
    #   SparkSession is the entry point of PySpark
    #   without SparkSession:
    #       Spark cannot start
    #       Cannot create DataFrames
    #       Cannot run SQL
    from pyspark.sql import SparkSession

    # Step 2 - Create Spark Session
    #   Used to configure Spark
    #   .appName ? gives application name, name appears in Spark UI, Logs, Cluster monitoring
    #   .getOrCreate ? if spark session exists -> use it, else create new spark session
    spark = SparkSession.builder \
    .appName("Day6 PySpark SQL") \
    .getOrCreate()

    # Step 3 - Print Confirmation
    print("Spark Session Started")

    # Step 4 - Create Orders Data
    orders_data = [
        (1, 101, "Pune", 500),
        (2, 102, "Mumbai", 800),
        (3, 101, "Pune", 1200),
        (4, 103, "Delhi", 700),
        (5, 102, "Mumbai", 400)
    ]

    # Step 5 - Define Column Names
    #   These are DataFrame Column names
    orders_cols = ["order_id", "customer_id", "city", "amount"]

    # Step 6 - Create DataFrame
    #   Converts Python list into Spark DataFrame.
    orders_df = spark.createDataFrame(orders_data, orders_cols)

    # Step 7 - Display Data
    print("\nOrders Data:")
    orders_df.show()

    '''
        +--------+-----------+------+------+
        |order_id|customer_id| city |amount|
        +--------+-----------+------+------+
        |1       |101        |Pune  |500   |
        |2       |102        |Mumbai|800   |
        |3       |101        |Pune  |1200  |
        |4       |103        |Delhi |700   |
        |5       |102        |Mumbai|400   |
        +--------+-----------+------+------+
    '''

    # Step 8 - Create Temporary View
    #   Converts DataFrame into SQL table-like view
    #   Now Spark SQL can access it
    #   DataFrame → SQL View (orders)
    #   Spark SQL cannot directly query Python variables, It queries Views.
    orders_df.createOrReplaceTempView("orders")
    print("\nTemporary View Created: orders")


    # Note: Exists only inside current Spark session, Removed when Spark Stops
    # spark.sql ? execute SQL queries
    # sum(amount) ? 500 + 800 + 1200 + 700 + 400
    print("\nTotal Revenue:")
    spark.sql("""
        SELECT SUM(amount) AS total_revenue
        FROM orders
    """).show()

    '''
        +-------------+
        |total_revenue|
        +-------------+
        |3600         |
        +-------------+
    '''

    # Use Case: Finance team wants:
    #    daily revenue
    #    monthly revenue
    #    yearly revenue

    print("\nRevenue by City:")
    spark.sql("""
        SELECT city, SUM(amount) AS total_revenue
        FROM orders
        GROUP BY city
    """).show()

    '''
        Grouping
            Pune
                500 + 1200 = 1700
            Mumbai
                800 + 400 = 1200
            Delhi
                700
            Output
                +------+-------------+
                |city  |total_revenue|
                +------+-------------+
                |Pune  |1700         |
                |Mumbai|1200         |
                |Delhi |700          |
                +------+-------------+

        Management wants:
            Top performing cities
            Sales distribution
            Regional reports
    '''

    # High Value Orders, Filtering rows
    print("\nOrders > 700:")
    spark.sql("""
        SELECT *
        FROM orders
        WHERE amount > 700
    """).show()

    '''
        +--------+-----------+------+------+
        |order_id|customer_id| city |amount|
        +--------+-----------+------+------+
        |2       |102        |Mumbai|800   |
        |3       |101        |Pune  |1200  |
        +--------+-----------+------+------+

    Use Case:
        VIP orders
        Fraud detection
        Premium customers
    '''

    customers_data = [
        (101, "Rahul"),
        (102, "Anita"),
        (103, "Suresh")
    ]

    customers_cols = ["customer_id", "customer_name"]

    customers_df = spark.createDataFrame(customers_data, customers_cols)

    customers_df.createOrReplaceTempView("customers")

    print("\nCustomers Temp View Created")

    # JOIN combines data from multiple tables
    # Take all rows from left table
    
    print("\nJoin Orders + Customers:")
    spark.sql("""
    SELECT 
        o.order_id,
        c.customer_name,
        o.city,
        o.amount
    FROM orders o
    LEFT JOIN customers c
    ON o.customer_id = c.customer_id
    """).show()

    '''
        +--------+-------------+------+------+
        |order_id|customer_name| city |amount|
        +--------+-------------+------+------+
        |1       |Rahul        |Pune  |500   |
        |2       |Anita        |Mumbai|800   |
        |3       |Rahul        |Pune  |1200  |
        |4       |Suresh       |Delhi |700   |
        |5       |Anita        |Mumbai|400   |
        +--------+-------------+------+------+

    Use Case:
        Companies constantly perform joins:
            Orders + Customers
            Employees + Departments
            Transactions + Account
    '''

    # Create Global Temporary View
    # temporary view ? session only
    # global temp view ? Available across spark sessions
    orders_df.createOrReplaceGlobalTempView("global_orders")

    print("\nGlobal Temp View Created")

    # Access global view
    print("\nReading Global Temp View:")

    # global_temp ? stores global views inside special database
    spark.sql("""
        SELECT *
        FROM global_temp.global_orders
    """).show()

    # Stops Spark Engine and releases resources
    spark.stop()
    print("Spark Session Stopped")

    '''
        +--------+-----------+------+------+
        |order_id|customer_id| city |amount|
        +--------+-----------+------+------+
        |1       |101        |Pune  |500   |
        |2       |102        |Mumbai|800   |
        |3       |101        |Pune  |1200  |
        |4       |103        |Delhi |700   |
        |5       |102        |Mumbai|400   |
        +--------+-----------+------+------+    
    '''

Temporary View
    createOrReplaceTempView("orders")

    - Session level
    - Removed when Spark stops

Global Temporary View
    createOrReplaceGlobalTempView("global_orders")

    - Available across sessions
    - Must access using:
        global_temp.view_name


Q1: Why PySpark SQL when DataFrame API exists?
    SQL is easier for analysts + SQL developers.

Q2: Temp vs Global Temp View?
    Temp View → Session only
    Global Temp → Cross session

Q3: Is PySpark SQL slower than DataFrame?
    No. Both use Spark Optimizer (Catalyst).

Industry Flow:
    In companies:
        Data Source
        ↓
        PySpark DataFrame
        ↓
        Create View
        ↓
        Run SQL
        ↓
        Generate Reports
        ↓
        Store Results in Hive/S3/Snowflake    

Summary:
    Today we learned:
        How to run SQL on DataFrames
        Temporary Views
        Global Temporary Views
        SQL Aggregations
        Filtering
        JOINS
        Business Queries
        Mixing SQL + PySpark

PySpark SQL allows Data Engineers to use SQL syntax on distributed Spark DataFrames 
for big data processing.        