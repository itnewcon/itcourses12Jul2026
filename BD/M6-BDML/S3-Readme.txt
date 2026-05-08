Big Data Tools and Spark Basics

Part 1 – Introduction to Apache Spark
    Yesterday we understood what Big Data is and why traditional systems cannot handle 
    very large datasets

    Today we will learn one of the most powerful tools used for Big Data processing 
    - Apache Spark.

    Apache Spark = Fast Distributed Data Processing Engine

    Spark is an open-source framework used to process large datasets across multiple machines.

    It was developed to solve the limitations of Hadoop MapReduce

    Instead of processing data on disk again and again, Spark processes data in memory, which
    makes it much faster.


    Suppose a company has 5 TB of customer data.

    If one computer processes it → very slow.

    Spark solution:
        Split data across many machines and process in parallel

    Important Features of Spark
        In-memory computation
            Spark stores intermediate results in memory
        
            Result:
                Very fast processing

        Distributed processing
            Data is split across machines
            Example:
                1 TB data -> divided into 
                10 machines -> each processes 100 GB

        Multi-language support
            Spark supports
                Python (PySpark)
                Java
                Scala
                R

            Most companies use PySpark.

        Built-in libraries
            Spark provides libraries for:
                Spark SQL -> Quering data
                Spark MLib -> machine learning
                Spark Streaming -> real time processing
                GraphX -> graph analytics

        Why do you think companies prefer Spark over traditional tools?    

        faster
        scalable
        support ML



Part 2 – RDD vs DataFrame vs Dataset
    In Spark, data is stored and processed using special structures.

    These are 3 main ones:
        RDD
        DataFrame
        Dataset

    RDD = Fundamental data structure in Spark.

        RDD is a distributed collection of data

        Key properties:
            Immutable (can not change once created)
            Distributed across cluster
            Fault tolerant

        Example:
            Data: 1 2 3 4 5

            Distributed across nodes:
                Node 1 - 1,2
                Node 2 - 3,4
                Node 3 - 5

            Each node processes data in parallel

            RDD operations require more code and less optimization.


    DataFrame
        To make Spark easier to use, DataFrames were introduced
        DataFrame is similar to table in a database or Excel sheet

        Example:
            ID      Name    Age
            1       Ravi    25
            2       John    30

        Advantages:
            Structured Data
            Easy to Query
            Optimized by Spark Engine

        Most Spark projects use DataFrames

    Dataset ?
        Dataset combines
            RDD + DataFrame

            Distributed processing
            Structured Schema
            Type safety

        Note:
            Datasets are mainly used in Scala and Java

            In python we use:
                DataFrames

    Quick Comparison Table
    Feature	    RDD	        DataFrame	    Dataset
    Level	    Low-level	High-level	    High-level
    Schema	    No	        Yes	            Yes
    Performance	Moderate	High	        High
    Easy to use	No	        Yes	            Yes


Part 3 - Spark SQL Basics
    Spark allows us to query Big Data using SQL
    This is called Spark SQL

    It allows users to run SQL queries on big datasets
        SELECT name
        FROM employees
        WHERE age > 30

    Spark SQL is useful because:
        Many analysts alread know SQL
        So they can analyze big data easily

    Example concept in Spark:
        Load data -> Create table -> run SQL query

    Example flow:
        Data file -> DataFrame -> Register as table -> SQL query

Today we learned Spark basics and the different data structures used for processing data


Part 4 – Loading Large Datasets
    In real projects, data usually comes from files

    Common formats:
        CSV
        JSOn
        Database tables

        Spark can load large datasets easily

    Example:
        Loading dataset:
        
        create file: 
            employees.csv
            id,name,age,salary
            1,Ravi,25,50000
            2,Anu,30,60000
            3,John,28,55000

        Example:
        Create: bd_example.py
            from pyspark.sql.functions import col

            spark = SparkSession.builder \
                .appName("Food Delivery Pipeline Project") \
                .getOrCreate()
            print(" Spark Session Started")

            df = spark.read.csv("employees.csv",header=True, inferSchema=True)

            print("Raw Data Loaded")
            df.show()

            # Step 3 – Filter students with marks > 80
            df.filter(df.salary > 8000).show()

            # Step 4 – Select specific columns
            df.select("name","salary").show()

            #Step 5 – Count employees
            df.count()

            spark.stop()


        Run: 
            python bd_example.py

        SparkSession → entry point of Spark
        read.csv → loads data
        header=True → first row is column names
        inferSchema=True → detect data types

        df.show() -> displays data

        These are the basic Spark operations used in real projects

        What is Apache Spark?
        Fast distributed big data processing framework.

1. What is Apache Spark mainly used for?

A) Web development
B) Big Data processing
C) Graphic design
D) Game development

2. Which feature makes Apache Spark faster than traditional MapReduce?

A) Disk-based processing
B) In-memory computation
C) Single-node execution
D) Manual processing

3. Which language is commonly used to write Spark programs in Python?

A) SparkJava
B) PySpark
C) SparkScript
D) PyData

4. What is the full form of RDD in Spark?

A) Rapid Data Distribution
B) Resilient Distributed Dataset
C) Real Data Deployment
D) Remote Data Design

5. Which Spark data structure is similar to a table in a relational database?

A) RDD
B) DataFrame
C) Dataset
D) Graph

6. Which Spark data structure is considered the lowest-level API?

A) Dataset
B) DataFrame
C) RDD
D) Spark SQL

7. Spark SQL is mainly used for:

A) Writing machine learning models
B) Querying structured data using SQL
C) Designing web applications
D) Running operating systems

8. Which file format is commonly used to load large datasets into Spark?

A) CSV
B) JSON
C) Parquet
D) All of the above

9. Which of the following is an example of a Spark transformation?

A) show()
B) collect()
C) filter()
D) count()

10. Which of the following is an example of a Spark action?

A) filter()
B) select()
C) map()
D) show()        