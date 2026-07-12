PySpark SQL

    Understand PySpark SQL
    Create Temporary Views
    Execute SQL queries on DataFrames
    Perform aggregations using SQL
    Compare DataFrame API with SQL
    Generate business reports using SQL
    Build a sales reporting solution using PySpark SQL


we learned:
    Null Handling
    Finding Missing Values
    Filling Missing Values
    Removing Duplicate Records
    Data Cleaning Pipeline



Part 1 — What is PySpark SQL?

    PySpark SQL allows us to execute SQL queries on DataFrames.

    Instead of writing:
        df.filter(df.amount > 5000)

    We can write:
        SELECT *
        FROM sales
        WHERE amount > 5000

    This is very useful for SQL developers transitioning to PySpark.


Why PySpark SQL?
    Easy to learn for SQL Developers
    Simple syntax
    Fast distributed execution
    Integrated with Spark Engine
    Can process billions of records

Find Total Sales
Find top-selling products
Calculate average sales
Generate monthly reports

Part 2 — Create Sample Sales Data
    sales = [
        (101,"Laptop","Rahul","Pune",55000),
        (102,"Mouse","Amit","Mumbai",500),
        (103,"Keyboard","Neha","Delhi",1500),
        (104,"Laptop","Rahul","Pune",62000),
        (105,"Monitor","Priya","Chennai",12000),
        (106,"Mouse","Rahul","Pune",700)
    ]

columns = [
    "sale_id",
    "product",
    "customer",
    "city",
    "amount"
    ]

df = spark.createDataFrame(sales, columns)

df.show()


Part 3 — Create Temporary View

    SQL cannot directly access a DataFrame.

    We first create a Temporary View.

    Syntax
        df.createOrReplaceTempView("sales")

        df.createOrReplaceTempView("sales")

Now Spark SQL can query this view.        



Part 4 — Execute SQL Query

    Use:
    spark.sql()
    
    Syntax
        spark.sql("SELECT * FROM sales")

    result = spark.sql("""
                SELECT *
                FROM sales
                """)

    result.show()





Part 5 — Multi-column Join

Sometimes one column is not enough.
Customer id, City


multi_df = customer_df.join(
    orders_df,
    (
        (customer_df.customer_id == orders_df.customer_id)

        &

        ( customer_df.city == orders_df.city)
    ),

    "inner"
)

multi_df.show()


Why Multi-column Join?

    Improves accuracy.
    Useful when one column alone cannot uniquely identify a record.



Handling Duplicate Column Names
        
    After joining, duplicate column names may appear.

    Example:
        Both DataFrames contain:
        customer_id


    result = customer_df.join(
        orders_df,
        "customer_id"
    ).select(
        "customer_id",
        "name",
        "city",
        "product",
        "amount"
    )

    result.show()









Customers Table

Contains customer information.

Customer ID	Name	City
101	Rahul	Pune
102	Amit	Mumbai
103	Neha	Delhi
104	Priya	Chennai
Orders Table

Contains customer orders.

Order ID	Customer ID	City	Product	Amount
1	101	Pune	Laptop	55000
2	102	Delhi	Mouse	500
3	103	Delhi	Keyboard	1500
4	104	Bangalore	Monitor	12000

Notice carefully:

Customer 102

Customer Table

Customer ID = 102
City = Mumbai

Orders Table

Customer ID = 102
City = Delhi

Customer IDs match.

But cities do NOT.

Therefore this record should NOT join.

Step 1 — Create Customers DataFrame
customers = [

    (101, "Rahul", "Pune"),
    (102, "Amit", "Mumbai"),
    (103, "Neha", "Delhi"),
    (104, "Priya", "Chennai")

]

customer_columns = [

    "customer_id",
    "customer_name",
    "city"

]

customers_df = spark.createDataFrame(
    customers,
    customer_columns
)

print("Customers Data")

customers_df.show()
Output
Customers Data

+-----------+-------------+--------+
|customer_id|customer_name|city    |
+-----------+-------------+--------+
|101        |Rahul        |Pune    |
|102        |Amit         |Mumbai  |
|103        |Neha         |Delhi   |
|104        |Priya        |Chennai |
+-----------+-------------+--------+
Step 2 — Create Orders DataFrame
orders = [

    (1,101,"Pune","Laptop",55000),

    (2,102,"Delhi","Mouse",500),

    (3,103,"Delhi","Keyboard",1500),

    (4,104,"Bangalore","Monitor",12000)

]

order_columns = [

    "order_id",
    "customer_id",
    "city",
    "product",
    "amount"

]

orders_df = spark.createDataFrame(
    orders,
    order_columns
)

print("Orders Data")

orders_df.show()
Output
Orders Data

+--------+-----------+---------+---------+------+
|order_id|customer_id|city     |product  |amount|
+--------+-----------+---------+---------+------+
|1       |101        |Pune     |Laptop   |55000 |
|2       |102        |Delhi    |Mouse    |500   |
|3       |103        |Delhi    |Keyboard |1500  |
|4       |104        |Bangalore|Monitor  |12000 |
+--------+-----------+---------+---------+------+
Step 3 — Join Using Customer ID Only
print("Join Using Customer ID Only")

join_one_column = customers_df.join(

    orders_df,

    customers_df.customer_id == orders_df.customer_id,

    "inner"

)

join_one_column.show()
Output
+-----------+-------------+--------+--------+-----------+---------+---------+------+
|customer_id|customer_name|city    |order_id|customer_id|city     |product  |amount|
+-----------+-------------+--------+--------+-----------+---------+---------+------+
|101        |Rahul        |Pune    |1       |101        |Pune     |Laptop   |55000 |
|102        |Amit         |Mumbai  |2       |102        |Delhi    |Mouse    |500   |
|103        |Neha         |Delhi   |3       |103        |Delhi    |Keyboard |1500  |
|104        |Priya        |Chennai |4       |104        |Bangalore|Monitor  |12000 |
+-----------+-------------+--------+--------+-----------+---------+---------+------+

Notice something wrong?

Customer 102

Customer City

Mumbai

Order City

Delhi

Still matched.

Similarly,

Customer 104

Customer City

Chennai

Order City

Bangalore

Still matched.

This is an incorrect business result.

Step 4 — Multi-column Join

Now join using BOTH columns.

print("Join Using Customer ID and City")

multi_df = customers_df.join(

    orders_df,

    (

        (customers_df.customer_id == orders_df.customer_id)

        &

        (customers_df.city == orders_df.city)

    ),

    "inner"

)

multi_df.show()
Output
+-----------+-------------+-----+--------+-----------+-----+---------+------+
|customer_id|customer_name|city |order_id|customer_id|city |product  |amount|
+-----------+-------------+-----+--------+-----------+-----+---------+------+
|101        |Rahul        |Pune |1       |101        |Pune |Laptop   |55000 |
|103        |Neha         |Delhi|3       |103        |Delhi|Keyboard |1500  |
+-----------+-------------+-----+--------+-----------+-----+---------+------+

Only valid records remain.

Why Were Customers 102 and 104 Removed?
Customer 102

Customers Table

Customer ID = 102
City = Mumbai

Orders Table

Customer ID = 102
City = Delhi

Customer IDs match

City does not match

Result
Not Joined

Customer 104

Customers Table

Customer ID = 104
City = Chennai

Orders Table

Customer ID = 104
City = Bangalore

Customer IDs match

City does not match

Result

Not Joined

Step 5 — Remove Duplicate Columns

After joining, you may see duplicate customer_id and city columns because both DataFrames contain them.

Use aliases to select only the required columns.

from pyspark.sql.functions import col

c = customers_df.alias("c")
o = orders_df.alias("o")

result = c.join(

    o,

    (

        (col("c.customer_id") == col("o.customer_id"))

        &

        (col("c.city") == col("o.city"))

    ),

    "inner"

).select(

    col("c.customer_id"),
    col("c.customer_name"),
    col("c.city"),
    col("o.order_id"),
    col("o.product"),
    col("o.amount")

)

result.show()
Output
+-----------+-------------+-----+--------+---------+------+
|customer_id|customer_name|city |order_id|product  |amount|
+-----------+-------------+-----+--------+---------+------+
|101        |Rahul        |Pune |1       |Laptop   |55000 |
|103        |Neha         |Delhi|3       |Keyboard |1500  |
+-----------+-------------+-----+--------+---------+------+





