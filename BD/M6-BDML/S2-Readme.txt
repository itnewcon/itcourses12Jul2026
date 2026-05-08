Big Data Tools and Spark Basics
    In the previous session we understood what Big Data is.
    Today we will learn about the Big Data ecosystem tools and Apache Spark basics

    What tools are used in Big Data
    Why Apache Spark is very popular
    Spark architecture
    Spark components

Big Data Ecosystem Tools
    Big Data processing requires multiple tools working together.
    This collection is called the Big Data Ecosystem

    Let us understand some important tools.

    Hadoop
    Hadoop is the foundation of BDS

    it helps in:
        Storing huge data
        Processing distributed data

    Hadoop has two main parts:
        HDFS
            used to store large files across many machines

            If we have 1 TB data, Hadoop will divide it into multiple blocks 
            and store across servers.

            Advantages:
                Fault tolerance
                Distributed Storage
                Scalable

            MapReduce
                MapReduce is the processing engine of Hadoop

                It works in two phases:
                    Map Phase
                        Data is divided and processed in parallel

                    Reduce Phase
                        Results are combined to produce final output
                    
                    However, MapReduce is slow for modern analytics, which is why Spark became popular.

Apache Spark
    Apache Spark is a fast distributed data processing engine.

    Spark can process:
        Batch data
        Streaming data
        Machine Learning
        Graph processing

    Spark is 100x faster than Hadoop MapReduce because it processes data in memory

Apache Kafka
    Kafka is used for real-time data streaming.

    Example sources of streaming data:
        Banking transactions
        Social media feeds
        IoT sensor data
        Website cliks

    Kafka works like a data pipeline

Apache Hive
    Hive is a data warehouse system built on Hadoop

    it allows us to run SQL queries on big data

    Instead of writing complex MapReduce code, we can simply write:

    SELECT * 
    FROM sales
    WHERE amount > 5000;

    Hive converts SQL queries into MapReduce or Spark jobs.


NoSQL Databases
    Traditional databases cannot handle massive unstructured data        

    So we use NoSQL databases.
    
    Examples:
        • MongoDB
        • Cassandra
        • HBase

    They store:
        • JSON data
        • Semi-structured data
        • Large scale distributed data

        Example document in MongoDB:
            {
                "name": "Rahul",
                "city": "Pune",
                "purchase": 5000
            }


Why Spark is Used for Big Data Analytics
    Spark is widely used because of several advantages.
    Speed
        Spark processes data in memory.
        This makes it 10x to 100x faster than Hadoop MapReduce.

    Easy APIs
        Spark supports multiple languages:
            • Python
            • Scala
            • Java
            • R

    Example PySpark code:
        df.show()

    Very simple.

Machine Learning Support
    Spark includes MLlib, which supports:
        • Classification
        • Clustering
        • Recommendation systems

    Real-time processing
        Spark can process streaming data using Spark Streaming.

    Scalability
        Spark can run on:
            • Single machine
            • Hadoop cluster
            • Cloud platforms  


Now we will perform some basic Spark operations

    Spark Session
        from pyspark.sql import SparkSession

        spark = SparkSession.builder \
                .appName("BigDataDemo") \
                .getOrCreate()

        This creates a Spark session, which is the entry point to Spark.

    Load CSV Dataset
        df = spark.read_csv("sales.csv",header=True, inferSchema=True)

        header = True -> First row is column names
        inferSchema=True -> Spark automatically detects data types

    Show Data
        df.show()

        Displays dataset rows

    Select Columns
        df.select("product","amount").show()

        Displays specific columns

    Filter Data
        Sales greater than 5000

        df.filter(df.amount > 5000).show()

    GroupBy Operation
        total sales per product

        df.groupBy("product").sum("amount").show()



1. What is the main purpose of Big Data tools?

A) To store small files
B) To process large volumes of data
C) To design websites
D) To create mobile applications

2. Which technology is mainly used for distributed storage in Big Data?

A) MySQL
B) HDFS
C) HTML
D) CSS

3. Which component of Hadoop is responsible for processing data?

A) HDFS
B) MapReduce
C) Hive
D) Kafka

4. Which Big Data tool is known for fast in-memory data processing?

A) Hadoop
B) Spark
C) Hive
D) HBase

5. Apache Kafka is mainly used for:

A) Web development
B) Real-time data streaming
C) Image processing
D) Mobile applications

6. Apache Hive allows users to query Big Data using:

A) Java
B) SQL
C) Python
D) C++

7. Which type of database is designed to handle unstructured and semi-structured data?

A) Relational Database
B) NoSQL Database
C) Oracle Database
D) MySQL

8. Which of the following is an example of a NoSQL database?

A) PostgreSQL
B) MongoDB
C) SQL Server
D) Oracle

9. In Apache Spark architecture, the Driver program is responsible for:

A) Storing data
B) Executing tasks directly
C) Controlling and coordinating the Spark application
D) Replacing executors

10. Executors in Spark are responsible for:

A) Running SQL queries only
B) Executing tasks and processing data
C) Managing cluster resources
D) Installing software

11. Which component manages resources in a Spark cluster?

A) Driver
B) Executor
C) Cluster Manager
D) Worker

12. Which Spark component provides machine learning algorithms?

A) Spark SQL
B) Spark Streaming
C) MLlib
D) GraphX

13. Which Spark module is used for processing structured data using SQL queries?

A) Spark SQL
B) Spark Core
C) MLlib
D) GraphX

14. Which DataFrame operation is used to filter rows based on a condition?

A) select()
B) groupBy()
C) filter()
D) join()

15. Which DataFrame function is used to perform aggregation operations?

A) show()
B) select()
C) groupBy()
D) printSchema()



2. What is Hadoop?

    Answer:

    Hadoop is an open-source framework used for distributed storage and processing of big data.

    It allows data to be stored and processed across multiple machines in a cluster.

    Main components of Hadoop:

    HDFS – Distributed storage system

    MapReduce – Data processing framework

    YARN – Resource management system

3. What is HDFS?

    Answer:

    HDFS stands for Hadoop Distributed File System.

    It is used to store very large files across multiple machines.

    Features:

    Distributed storage

    Fault tolerance

    High scalability

    Data replication

    Example:
    A 1TB file is split into blocks and stored across different servers.    

4. What is Apache Spark?

    Answer:

    Apache Spark is a fast distributed data processing engine used for big data analytics.

    It processes data in memory, which makes it much faster than Hadoop MapReduce.

    Spark can handle:

    Batch processing

    Real-time streaming

    Machine learning

    Graph processing

4. What is Apache Spark?

    Answer:

    Apache Spark is a fast distributed data processing engine used for big data analytics.

    It processes data in memory, which makes it much faster than Hadoop MapReduce.

    Spark can handle:

    Batch processing

    Real-time streaming

    Machine learning

    Graph processing


5. Why is Spark faster than Hadoop MapReduce?

Answer:

Spark is faster because it performs in-memory computation.

MapReduce reads and writes data to disk multiple times, which slows down processing.

Spark stores intermediate data in RAM, making it 10x to 100x faster.

6. What is the Spark Architecture?

Answer:

Spark architecture consists of three main components:

Driver

The driver is the main program that controls the Spark application.

Responsibilities:

Creates Spark session

Divides tasks

Sends tasks to executors

Executors

Executors are worker nodes that perform computations.

Responsibilities:

Execute tasks

Process data

Return results to the driver

Cluster Manager

The cluster manager manages resources in the cluster.

Examples:

YARN

Kubernetes

Spark Standalone

7. What is SparkSession?

Answer:

SparkSession is the entry point for working with Spark.

It is used to create DataFrames and execute Spark operations.

Example:

from pyspark.sql import SparkSession

spark = SparkSession.builder.appName("Demo").getOrCreate()


8. What is a DataFrame in Spark?

Answer:

A DataFrame is a distributed collection of structured data organized into rows and columns.

It is similar to a table in a database or a table in Excel.

Example:

Name	Age	City
Rahul	25	Pune
Amit	30	Mumbai

9. What are some common DataFrame operations?

Answer:

Common operations include:

show() → display data

select() → select columns

filter() → filter rows

groupBy() → aggregation

orderBy() → sorting

Example:

df.filter(df.age > 25).show()


10. What is Spark SQL?

Answer:

Spark SQL is a Spark module used to process structured data using SQL queries.

It allows users to run SQL queries on DataFrames.

Example:

df.createOrReplaceTempView("employees")

spark.sql("SELECT * FROM employees WHERE age > 25")




11. What is Spark Streaming?

Answer:

Spark Streaming is used for real-time data processing.

It processes live data streams such as:

Sensor data

Social media feeds

Website logs

Financial transactions

12. What is MLlib?

Answer:

MLlib is the machine learning library of Apache Spark.

It provides algorithms for:

Classification

Regression

Clustering

Recommendation systems

Example algorithms:

Logistic Regression

Decision Trees

K-Means

13. What is GraphX?

Answer:

GraphX is a Spark component used for graph processing and network analysis.

It is useful for applications such as:

Social networks

Recommendation systems

Fraud detection

14. What is Apache Kafka?

Answer:

Apache Kafka is a distributed streaming platform used for real-time data pipelines.

It is commonly used to collect and process streaming data.

Example flow:

Website → Kafka → Spark → Database

15. What is Hive?

Answer:

Hive is a data warehouse tool built on Hadoop that allows users to query big data using SQL-like language called HiveQL.

Example query:

SELECT * FROM sales WHERE amount > 1000;

Hive converts SQL queries into MapReduce or Spark jobs.

16. What are NoSQL databases?

Answer:

NoSQL databases are non-relational databases designed for large-scale distributed data storage.

They support:

Structured data

Semi-structured data

Unstructured data

Examples:

MongoDB

Cassandra

HBase

17. What is the difference between select() and filter() in Spark?

Answer:

Function	Purpose
select()	Used to choose specific columns
filter()	Used to select rows based on conditions

Example:

df.select("name","age")
df.filter(df.age > 30)
18. What is groupBy() in Spark?

Answer:

groupBy() is used to group data based on a column and perform aggregation operations.

Example:

df.groupBy("product").sum("sales")

This calculates total sales per product.

19. What are the advantages of Apache Spark?

Answer:

Advantages include:

Very fast processing

In-memory computation

Supports multiple languages (Python, Java, Scala, R)

Built-in machine learning library

Supports batch and streaming data

20. What industries use Big Data?

Answer:

Big Data is widely used in:

Banking and Finance

Healthcare

E-commerce

Telecommunications

Social media

Transportation

Example:
E-commerce companies use Big Data for recommendation systems.