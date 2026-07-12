Group BY and Aggregations

Understand why aggregations are used in DE
Use groupBy to group distributed data
Perform aggregation functions:
    sum()
    avg()
    count()
    min()
    max()


Use agg() to perfom multiple aggregations together
Build business reports from large datasets
Create a revenue analytics project in Databricks


Yesterday we learned:
    Inner Join
    Left Join
    Multi-column join
    Orders and Customers integration

    GroupBy and Aggregations

What is Aggregation ?

    Aggregation means:
        Combining multiple rows into summarized information
        Instead of viewing every sales record individuatlly.

    We calculate:
        Total Sales
        Average Sales
        Number of Orders
        Highest Sale
        Lowest Sale



This is done using GroupBy and Aggregations.

Sample Dataset
Order ID	Customer	City	Product	Amount
1	Rahul	Pune	Laptop	55000
2	Rahul	Pune	Mouse	500
3	Amit	Mumbai	Laptop	62000
4	Neha	Delhi	Keyboard	1500
5	Rahul	Pune	Monitor	12000
6	Amit	Mumbai	Mouse	700
Step 1 — Create DataFrame

Run this cell in Databricks.

sales = [

    (1,"Rahul","Pune","Laptop",55000),
    (2,"Rahul","Pune","Mouse",500),
    (3,"Amit","Mumbai","Laptop",62000),
    (4,"Neha","Delhi","Keyboard",1500),
    (5,"Rahul","Pune","Monitor",12000),
    (6,"Amit","Mumbai","Mouse",700)

]

columns = [

    "order_id",
    "customer",
    "city",
    "product",
    "amount"

]

sales_df = spark.createDataFrame(
    sales,
    columns
)

sales_df.show()
Output
+--------+--------+-------+---------+------+
|order_id|customer|city   |product  |amount|
+--------+--------+-------+---------+------+
|1       |Rahul   |Pune   |Laptop   |55000 |
|2       |Rahul   |Pune   |Mouse    |500   |
|3       |Amit    |Mumbai |Laptop   |62000 |
|4       |Neha    |Delhi  |Keyboard |1500  |
|5       |Rahul   |Pune   |Monitor  |12000 |
|6       |Amit    |Mumbai |Mouse    |700   |
+--------+--------+-------+---------+------+


groupBy()
    groupBy() groups rows having the same value.

    df.groupBy("column_name")

SUM()

Import aggregation functions.
from pyspark.sql.functions import sum

Find total revenue per customer.

    sales_df.groupBy("customer").agg(

        sum("amount").alias("total_revenue")

    ).show()
Output
    +--------+-------------+
    |customer|total_revenue|
    +--------+-------------+
    |Rahul   |67500        |
    |Amit    |62700        |
    |Neha    |1500         |
    +--------+-------------+
Understanding SUM

Rahul
    55000
    500
    12000
    =
    67500

Hands-On 1
    Find total revenue for each city.






AVG()
    from pyspark.sql.functions import avg

    sales_df.groupBy("customer").agg(

        avg("amount").alias("average_sale")

    ).show()
    
    Output
        +--------+------------+
        |customer|average_sale|
        +--------+------------+
        |Rahul   |22500.0     |
        |Amit    |31350.0     |
        |Neha    |1500.0      |
        +--------+------------+

    Hands-On 2
        Find average sales for each product.



Part 5 — COUNT()
    from pyspark.sql.functions import count

    sales_df.groupBy("customer").agg(

        count("*").alias("number_of_orders")

    ).show()

    Output
        +--------+----------------+
        |customer|number_of_orders|
        +--------+----------------+
        |Rahul   |3               |
        |Amit    |2               |
        |Neha    |1               |
        +--------+----------------+

Hands-On 3
    Find number of orders for every city.

Part 6 — MAX()
    from pyspark.sql.functions import max

    sales_df.groupBy("customer").agg(

        max("amount").alias("highest_purchase")

    ).show()
Output
    +--------+----------------+
    |customer|highest_purchase|
    +--------+----------------+
    |Rahul   |55000           |
    |Amit    |62000           |
    |Neha    |1500            |
    +--------+----------------+

Part 7 — MIN()
    from pyspark.sql.functions import min

    sales_df.groupBy("customer").agg(

        min("amount").alias("lowest_purchase")

    ).show()

    Output
        +--------+---------------+
        |customer|lowest_purchase|
        +--------+---------------+
        |Rahul   |500            |
        |Amit    |700            |
        |Neha    |1500           |
        +--------+---------------+


Multiple Aggregations using agg()

Instead of running separate queries,

use one query.

from pyspark.sql.functions import sum, avg, count, min, max

sales_df.groupBy("customer").agg(

    sum("amount").alias("total_revenue"),

    avg("amount").alias("average_sale"),

    count("*").alias("orders"),

    max("amount").alias("highest_sale"),

    min("amount").alias("lowest_sale")

).show()
Output
+--------+-------------+------------+------+-------------+------------+
|customer|total_revenue|average_sale|orders|highest_sale |lowest_sale |
+--------+-------------+------------+------+-------------+------------+
|Rahul   |67500        |22500.0     |3     |55000        |500         |
|Amit    |62700        |31350.0     |2     |62000        |700         |
|Neha    |1500         |1500.0      |1     |1500         |1500        |
+--------+-------------+------------+------+-------------+------------+
Part 9 — Group By City
    from pyspark.sql.functions import sum

    sales_df.groupBy("city").agg(

        sum("amount").alias("city_revenue")

    ).show()
    Output
    +-------+------------+
    |city   |city_revenue|
    +-------+------------+
    |Pune   |67500       |
    |Mumbai |62700       |
    |Delhi  |1500        |
    +-------+------------+



Part 10 — Group By Product
from pyspark.sql.functions import sum, count

sales_df.groupBy("product").agg(

    count("*").alias("orders"),

    sum("amount").alias("revenue")

).show()
Output
+---------+------+--------+
|product  |orders|revenue |
+---------+------+--------+
|Laptop   |2     |117000  |
|Mouse    |2     |1200    |
|Keyboard |1     |1500    |
|Monitor  |1     |12000   |
+---------+------+--------+
Hands-On Project
Revenue Analytics Project
Step 1

Create the Sales DataFrame.

(Use the code from Step 1.)

Step 2

Display Data

sales_df.show()
Step 3

Total Revenue by Customer

from pyspark.sql.functions import sum

sales_df.groupBy("customer").agg(

    sum("amount").alias("total_revenue")

).show()
Step 4

Revenue by City

sales_df.groupBy("city").agg(

    sum("amount").alias("city_revenue")

).show()
Step 5

Revenue by Product

sales_df.groupBy("product").agg(

    sum("amount").alias("product_revenue")

).show()
Step 6

Complete Business Report

from pyspark.sql.functions import sum, avg, count, max, min

sales_df.groupBy("customer").agg(

    sum("amount").alias("total_revenue"),

    avg("amount").alias("average_sale"),

    count("*").alias("orders"),

    max("amount").alias("highest_sale"),

    min("amount").alias("lowest_sale")

).show()



Mini Assignments
Assignment 1

Create an Employee DataFrame.

Generate:

Department-wise Total Salary
Average Salary
Employee Count
Assignment 2

Create a Student DataFrame.

Generate:

Class-wise Average Marks
Highest Marks
Lowest Marks
Assignment 3

Create a Product DataFrame.

Generate:
    Product-wise Revenue
    Number of Orders
    Maximum and Minimum Sales
    
Assignment 4

Create an Orders DataFrame.

Generate:
    City-wise Revenue
    Customer-wise Revenue
    Overall Business Summary

Interview Questions
    Q1. What is groupBy() in PySpark?
    Q2. What is an aggregation function?
    Q3. What is the difference between groupBy() and agg()?
    Q4. How do you calculate total revenue in PySpark?
    Q5. Why do we use alias() with aggregation functions?
    Q6. Can multiple aggregation functions be applied together?
    Q7. What happens if groupBy() is not used before an aggregation?