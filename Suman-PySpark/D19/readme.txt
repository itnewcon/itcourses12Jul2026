Window Functions in PySpark

Learning Goal

    Understand what Window Functions are in PySpark
    Create Window Specifications using Window.partitionBy()
    Use row_number()
    Use rank()
    Use dense_rank()
    Understand the difference between Row Number, Rank, and Dense Rank
    Perform advanced analytical calculations without grouping data
    Build an Employee Salary Ranking project using Databricks


    we learned:
        ✔ groupBy()
        ✔ sum()
        ✔ avg()
        ✔ count()
        ✔ min()
        ✔ max()
        ✔ agg()
        ✔ Revenue Analytics Project

    Today we will learn one of the most powerful features in PySpark:
    Window Functions


Part 1 — What are Window Functions?
Normally, when we use groupBy(), rows are combined into one summary row.

IT   18000000
HR   22000000

individuatl employee records are lost

Sometimes we need to:
    Keep every employee record
    Calculate rankings
    Compare employees within their department
    Find top earners

This is where Window Functions are used.

A company wants to identify:

    Highest-paid employee in each department
    Top 3 salespeople in each region
    Latest order per customer
    First transaction for every account

Window Functions solve these problems.



Part 2 — Create Employee Data

    Run this code in Databricks.

    employees = [

        (101,"Rahul","IT",75000),

        (102,"Amit","IT",85000),

        (103,"Neha","HR",65000),

        (104,"Priya","HR",65000),

        (105,"John","Finance",90000),

        (106,"Sara","Finance",85000),

        (107,"Rohan","IT",85000)

    ]

    columns = [
        "emp_id",
        "name",
        "department",
        "salary"
    ]

    employee_df = spark.createDataFrame(
        employees,
        columns
    )

    employee_df.show()



Part 3 — Import Required Libraries
    from pyspark.sql.window import Window

    from pyspark.sql.functions import *


    Window defines how the data should be partitioned and ordered.

Part 4 — Creating a Window Specification

    A Window Specification tells Spark:
        How to divide the data
        How to sort the data
        
    Syntax
        window_spec = Window.partitionBy("department").orderBy(col("salary").desc())

    First divide data by department.

Then sort employees within each department by salary in descending order.



Part 5 — row_number()
    row_number() assigns a unique sequential number to each row.
    Even if salaries are the same, every row gets a different number.

    window_spec = Window.partitionBy(
            "department"
        ).orderBy(
            col("salary").desc()
        )

        result = employee_df.withColumn(
            "row_number",
             row_number().over(window_spec)
        )

        result.show()

+------+-----+----------+------+----------+
|emp_id|name |department|salary|row_number|
+------+-----+----------+------+----------+
|102    |Amit|IT        |85000  |1          |
|107    |Rohan  |IT|    85000   |2          |
|101|Rahul      |IT     |75000  |3          |
|103|Neha   |HR         |65000  |1      |
|104|Priya|HR|65000|2|
|105|John|Finance|90000|1|
|106|Sara|Finance|85000|2|
+------+-----+----------+------+----------+





Part 6 — rank()

rank() assigns the same rank to equal values.

The next rank is skipped.

result = employee_df.withColumn(

    "rank",

    rank().over(window_spec)

)

result.show()
Output
IT Department

85000 → Rank 1

85000 → Rank 1

75000 → Rank 3

Notice:

Rank 2 is skipped.

Hands-On 2

Find salary ranks for all employees.

Part 7 — dense_rank()

    dense_rank() also assigns the same rank for equal values.

    But it does not skip the next rank.

    result = employee_df.withColumn(

        "dense_rank",

        dense_rank().over(window_spec)

    )

    result.show()
Output
IT Department

85000 → Rank 1

85000 → Rank 1

75000 → Rank 2
Difference Between row_number(), rank(), and dense_rank()
Salary	row_number	rank	dense_rank
85000	1	1	1
85000	2	1	1
75000	3	3	2









