
Learning Goal:
    Understand SparkSession
    Create DataFrames manually
    Display DataFrame data
    Understand DataFrame schema
    Use show()
    Use printSchema()
    Build and run their first PySpark application
    Understand how DataFrames are the foundation of PySpark


Part 1 — What is PySpark?
    PySpark is the Python API for Apache Spark.
    It allows Python developers to process:
        Large datasets - 1 PB, TB, HB
        Distributed data - Processed on multiple nodes
        Structured data
        Streaming data

    using Python syntax.

    What is a DataFrame?
        A DataFrame is the most important data structure in PySpark.


In PySpark this table becomes a DataFrame
    ID	Name	Marks
    101	Rahul	85
    102	Amit	90
    103	Neha	75


DatBricks - default spark session

What is SparkSession?
    SparkSession is the entry point to PySpark.

    Without SparkSession:
        You cannot:
            Create DataFrames
            Read Files
            Execute SQL
            Process Data

    Before driving car, start the engine.
    Before using PySpark, create SparkSession.

Creating SparkSession
    In Databricks:
        SparkSession is automatically available.

    You can verify by typing:
        $ spark

    Output:
        SparkSession Object Details    


Standalone PySaprk Example:
    from pyspark.sql import SparkSession

    spark = SparkSession.builder \
            .appName("FirstPySparkProgram") \
            .getOrCreate()

    Import SparkSession
    ↓
    Create Application
    ↓
    Start Spark Engine
    ↓
    Ready to Process Data


Create First DataFrame
    students = [
        (101, "Rahul", 85),
        (102, "Amit", 90),
        (103, "Neha", 75)
    ]

    columns = [
        "student_id",
        "student_name",
        "marks"
    ]

    df = spark.createDataFrame(
        students,
        columns
    )

    DataFrame Created
    Data is now distributed and ready for processing.


    df.show()
    df.show(2)


    PrintSchema()
        df.printSchema()

        id : long 
        name: string
        marks: long

        schema tells spark:
            how to store data
            how to process data
            which operations are allowed

        Without schema:
            Data processing becomes difficult
    
df.count() ? count rows
df.columns ? view columns
df.dtypes ? view data types
df.first() ? gives first row

print( df.first() )

Assignment 1
    Create Customer DataFrame
    Columns:
        Customer ID
        Name
        City
    Display records and schema.

Assignment 2
    Create Product DataFrame

    Columns:
        Product ID
        Product Name
        Price

    Display records and schema.



