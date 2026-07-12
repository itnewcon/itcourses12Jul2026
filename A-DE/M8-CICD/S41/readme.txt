SQL Optimization + Spark Optimization + Kafka Tuning + Cost vs Performance

SQL
PySpark
Kafka
Snowflake
Data Pipelines

Optimization
    Bulding a Pipeline is easy

    Making it Faster, Cheaper, Scalable is the real challenge

Application -> Kafka -> Spark  ->  Snowflake -> Dashboard


Part 1 - SQL Optimization
    SELECT *
    FROM orders
    WHERE customer_id = 100;


    10 rows -> Fast
    100 rows -> Fast
    1 billion rows -> Slow

    Database scans entire table


Solution 1 : Without Index
    Search all rows

    With Index
        Database directly finds

    CREATE INDEX idx_customer
    ON orders(customer_id);


Solution 2 :Avoid SELECT *
    SELECT order_id, amount


Solution 3: Filter Early
    SELECT * 
    FROM orders;

    SELECT *
    FROM orders
    WHERE amount > 1000;

SQL Optimization RUles:
    Use indexes
    Filter early
    Avoid SELECT *
    Analyze execution plan



Part Optimization
    500 GB data

    Spark job takes:
        2 hours
    
    Can we optimize ?
        Yes

    Optimization 1: Use DataFrames
        df.select()
        df.count()
        df.show()

        Spark optimizer work on DataFrames

    Optimization 2: Cache Data
        Without cache:
            df.count()
            df.show()

            Spark read again and again

        with Cache:
            df.cache()

        df = Spark.read.csv("sales.csv")
        df.cache()
        df.count()
        df.show()

    Optimization 3: Partitioning
        Problem:
            One executor gets all data

        df.repartition(4)
        Executor 1 -> 25 GB
        2,3,4 -> 25 GB

    Why use cache()
        avoid recomputation    



Kafka Optimization
    Producer sends:
        100 messages/ sec

        System grows

        1,00,000 /sec

    Consumers becomes slow.

    Optimization 1 : Increase Partitions
        Topic: orders

        1 partition - Consumer 1

        4 partition - consumer 1, 2, 3, and 4

        Parallel Processing


        Create Topic:
            kafka-topics.bat --create ^
            --topic orders ^
            --partitions 4 ^
            --replication-factor 1 ^
            --bootstrap-server localhost:9092


    Optimization 2: Compression
        Producer:
            Compression.type = gzip

            less network traffic
            faster transmission

    Optimization 3: Batch Messages
        Instead of:
            1 message
            1 message

        Send:
            100 message Together

        Better throughput

    Optimization 4: Retention Policy
        Current:
            Keep forever

        Set retention:
            retention.ms=6048000000

        7 days


    Kafka Optimization RUles
        more partitions
        compression
        batching
        retention tuning

    

COST vs Performance
    Can we make it faster ? Yes
    How much will it cost ?

    Small Cluster: 2 Nodes
        5 K / month

        Runtime 30 min

    Large Cluster:
        10 Nodes
        50 K /month
        
        5 min Runtime

    Performance: High  Cost: High
    Low cost is low

    Senior Data Engineer Goal:
        Find Balance
            Fast enough + Cheap enough

            

HANDS-ON PRACTICE
Task 1: SQL Index
CREATE INDEX idx_amount
ON sales(amount);

Check query speed.

Task 2: Spark Cache
df.cache()

df.count()
df.show()

Observe performance.

Task 3: Kafka Topic

Create topic:

kafka-topics.bat --create ^
--topic sales ^
--partitions 4 ^
--replication-factor 1 ^
--bootstrap-server localhost:9092
🎯 INTERVIEW QUESTIONS
Q1

What is indexing?

Faster data lookup.

Q2

Why use Spark cache()?

Avoid recomputation.

Q3

Why increase Kafka partitions?

Parallel processing.

Q4

What is retention policy?

How long Kafka keeps messages.

Q5
What is cost vs performance trade-off?
Faster systems usually cost more.

Session Summary
    Today we learned:
        SQL Optimization
        Spark Optimization
        Kafka Optimization
        Cost vs Performance
        Real-world optimization strategies

    These concepts are used daily by:

        Data Engineers
        Big Data Engineers
        Platform Engineers
        Cloud Data Engineers