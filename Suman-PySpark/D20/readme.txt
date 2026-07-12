RDD Fundamentals



Learning Goal
    Understand what an RDD (Resilient Distributed Dataset) is
    Learn the differences between RDDs and DataFrames
    Create RDDs using different methods
    Apply common RDD transformations:
    map()
    flatMap()
    reduceByKey()
    Apply RDD actions:
    collect()
    count()
    take()
    first()
    Build a complete Word Count project using RDDs in Databricks


Part 1 — What is an RDD?
    RDD stands for:

    Resilient Distributed Dataset

    It is Spark's original distributed data structure.

    Resilient → Can recover automatically if a partition fails.
    Distributed → Data is split across multiple machines (partitions).
    Dataset → A collection of records.

    RDDs are immutable, meaning every transformation creates a new RDD.


Spark Evolution
    Spark Core
        ↓
    RDD
        ↓
    DataFrame
        ↓
    Dataset (Scala/Java)

    Today, DataFrames are preferred for most ETL and analytics because they are optimized by the Spark Catalyst Optimizer.


RDD vs DataFrame
Feature	    RDD	                    DataFrame
Structure	Unstructured	        Structured
Schema	    No	                    Yes
Performance	Slower	                Faster
Optimizer	No	                    Catalyst Optimizer
SQL Support	No	                    Yes
Recommended Today	Limited use	    Yes


Part 2 — Creating an RDD
    Method 1 — From a Python List
        Run the following in Databricks.
        numbers = [10, 20, 30, 40, 50]
        numbers_rdd = spark.sparkContext.parallelize(numbers)
        numbers_rdd.collect()
        Output
        [10, 20, 30, 40, 50]

    parallelize() converts a local Python collection into a distributed RDD.
        Python List
        ↓
        parallelize()
        ↓
        RDD
        ↓
        Partition 1
        Partition 2
        Partition 3

    Display the RDD
        numbers_rdd.collect()
        collect() brings all data back to the Driver.
        Use it only for small datasets.        

    Count Records
        numbers_rdd.count()
        Output
        5
    First Record
        numbers_rdd.first()
        Output
        10
    First Three Records
        numbers_rdd.take(3)
        Output
        [10,20,30]        