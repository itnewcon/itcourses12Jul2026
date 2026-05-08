Learning Objective
    Run SQL queries on PySpark DataFrame
    Create temporary views
    Create Global Temporary views
    Mix SQL + PySPark together
    Solve business queries using SQL

When do companies use PySpark SQL ?
    Many DE come from SQL Background

    df.groupBy("city").sum("amount")

    SELECT city, SUM(amount)
    FROM orders
    GROUP BY city

    PySpark supports this using Views

pyspark_sql.py
    from pyspark.sql import SparkSession
    spark = SparkSession.builder \
    .appName("Day6 PySpark SQL") \
    .getOrCreate()

    print("Spark Session Started")

    orders_data = [
        (1, 101, "Pune", 500),
        (2, 102, "Mumbai", 800),
        (3, 101, "Pune", 1200),
        (4, 103, "Delhi", 700),
        (5, 102, "Mumbai", 400)
    ]

    orders_cols = ["order_id", "customer_id", "city", "amount"]

    orders_df = spark.createDataFrame(orders_data, orders_cols)

    print("\nOrders Data:")
    orders_df.show()

    orders_df.createOrReplaceTempView("orders")
    print("\nTemporary View Created: orders")

    print("\nTotal Revenue:")
    spark.sql("""
        SELECT SUM(amount) AS total_revenue
        FROM orders
    """).show()


    print("\nRevenue by City:")
    spark.sql("""
        SELECT city, SUM(amount) AS total_revenue
        FROM orders
        GROUP BY city
    """).show()

    # High Value Orders
    print("\nOrders > 700:")
    spark.sql("""
        SELECT *
        FROM orders
        WHERE amount > 700
    """).show()



    customers_data = [
        (101, "Rahul"),
        (102, "Anita"),
        (103, "Suresh")
    ]

    customers_cols = ["customer_id", "customer_name"]

    customers_df = spark.createDataFrame(customers_data, customers_cols)

    customers_df.createOrReplaceTempView("customers")

    print("\nCustomers Temp View Created")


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


    orders_df.createOrReplaceGlobalTempView("global_orders")

    print("\nGlobal Temp View Created")

    # Access global view
    print("\nReading Global Temp View:")

    spark.sql("""
        SELECT *
        FROM global_temp.global_orders
    """).show()

    spark.stop()
    print("Spark Session Stopped")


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