Data Cleaning

Learning Goal,
    Understand why data cleaning is important
    Identify NULL and missing values
    Remove duplicate records
    Fill missing values using different techniques
    Drop rows containing NULL values
    Build a complete retail data cleaning pipeline
    Prepare clean datasets for analytics, machine learning, and reporting


we learned:
    ✔ select()
    ✔ filter()
    ✔ withColumn()
    ✔ drop()
    ✔ DataFrame Transformations
    ✔ Customer Transformation Pipeline

Today we will learn one of the most important real-world Data Engineering tasks:
Data Cleaning

Industry spends nearly 70–80% of a Data Engineer's time cleaning and preparing data before analysis.


Part 1 — What is Data Cleaning?

    Data Cleaning is the process of identifying and correcting:
        Missing values
        Duplicate records
        Incorrect values
        Invalid formats
        Inconsistent data

    Goal:
    Create high-quality datasets for analysis.

    Retail Sales Data

        Customer	Product	Amount
        Rahul	    Laptop	    55000
        Amit	    Mouse	    NULL
        Rahul	    Laptop	    55000
        Neha	    Keyboard	1500

        Problems:
            ✔ Missing Amount
            ✔ Duplicate Record

    Why Data Cleaning?
    Without cleaning:
        Wrong Reports
        Incorrect Machine Learning Models
        Duplicate Customers
        Inccorrect Revenue Calculations

Part 2 — Creating Sample Retail Dataset
    retail_data = [
        (101,"Rahul","Laptop",55000),
        (102,"Amit","Mouse",None),
        (103,"Neha","Keyboard",1500),
        (104,"Rahul","Laptop",55000),
        (105,None,"Monitor",12000),
        (106,"Priya",None,25000)
    ]

    columns = [
        "customer_id",
        "customer_name",
        "product",
        "amount"
    ]

    df = spark.createDataFrame(retail_data, columns)
    df.show()



Part 3 — Understanding NULL Values

    NULL means:
    The value is missing or unknown.

    Examples:
        Customer Name Missing
        Salary Missing
        Product Missing
        Email Missing

    NULL is not:
        0
        Empty String
        False

Finding NULL Values

    Import function:

    from pyspark.sql.functions import col

    Find rows where Amount is NULL.

    df.filter(
        col("amount").isNull()
    ).show()


    Find Customer Name NULL
    df.filter(
        col("customer_name").isNull()
    ).show()


    Find Product NULL
    df.filter(
        col("product").isNull()
    ).show()

Hands-On 1
    Display all rows where:
    Customer Name is NULL.


Part 4 — Dropping NULL Values

    Sometimes incomplete records should be removed.

    Syntax
        df.na.drop()

    clean_df = df.na.drop()
    clean_df.show()

    Rows containing NULL values are removed.



