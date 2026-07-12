Spark Performance Tuning

Learning Goal
    Understand why spark performance tuning is important
    learn about partitions and Partitioning
    Understand how Spark distributes data
    Use repartition() and coalesce()
    Learn caching using cache()
    Understand persistence using persist()
    Compare performance with and without caching
    Optimize Spark applications for faster execution in Databricks 



Part 1 — Why Performance Tuning?

    In the real world, Spark processes:
        Millions of rows
        Billions of rows
        Terabytes of data
        Petabytes of data

    poorly optimized spark jobs can:
        take hours to complete
        consume excessive cluster resources
        increase cloud costs

    Performance tuning helps spark jobs run:
        faster
        more efficiently
        at lower cost



Suppose Netflix processes viewing data.

    Daily records:
    3 Billion+

    Without optimization:
    4 Hours

    After optimization:
    35 Minutes

    Same result.
    Much faster.


Part 2 — What is Partitioning?
    Spark never processes all data on one machine.

    Instead, Spark divides data into partitions.

    Example:

    1000 Records
    ↓
    Partition 1
    250 Records
    ↓
    Partition 2
    250 Records
    ↓
    Partition 3
    250 Records
    ↓
    Partition 4
    250 Records

    Each partition can be processed in parallel.

Why Partitioning?
    Benefits:
        ✔ Parallel Processing
        ✔ Better CPU Utilization
        ✔ Faster Execution
        ✔ Better Cluster Performance


Create Sample Data

    Run in Databricks.

        numbers = list(range(1,1001))
        rdd = spark.sparkContext.parallelize(numbers)
        print("Number of Partitions:")
        print(rdd.getNumPartitions())







