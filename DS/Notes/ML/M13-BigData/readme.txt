BigData
    Extremely large datasets that cannot be processed using normal tools like excel or
    simple python

    The 5 V's of BigData

    Volume  Huge amount of data
    Velocity    Fast data generation
    Variety     Different formats (text,image,video)
    Veracity    Data uncertainty
    Value       Extract useful insights

    Facebook: billions of posts daily
    Netflix: streaming data
    Amazon: purchase logs
    IoT sensors:real time data

    Distributed systems

    Hadoop - framework storing big data, processing big data

    HDFS - Hadoop Distributed File System
        stores data across multiple machines
        fault tolerant

    MapReduce
        process data in parallel
        Map
        Reduce

    Hello World -> Hello,1  World,1

    Before reducing, the system groups identical keys together

    Hello,1 
    Hello,1 
    Hello,1 
    Hello,1 
    Hello,1 
    Hello,1 
    Hello,1 

    World,1
    World,1
    World,1

    The framework groups them as 
    Hello -> [1,1,1,1,1,1,1]
    World -> [1,1,1]


    Reduce functions sums the values for each word:
    Hello -> 5
    World -> 3


    Map: Break data into key-value pairs
    Shuffle: Group by key
    Reduce: Aggregate value for each key

    Hadoop is disk based processing, complex, not good for real-time analytics


Apache Spark
    Spark is fast big data processing engine
    It processes data in memory
    much faster than Hadoop MapReduce

Spark Core Components
    Spark Core
    Spark SQL
    Spark Streaming
    MLlib

PySpark for Big Data Analytics

What is PySpark ?
    PySpark = Python API for Apache Spark

    when to use ?
        Dataset > RAM
        Million of rows
        Distributed processing needed

    pip install pyspark
    