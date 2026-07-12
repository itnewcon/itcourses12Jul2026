Kafka + Spark Streaming

Topics covered:
    Structured Streaming
    Kafka + Spark Integration
    Window Operations
    Exactly-Once Semantics
    Hands-On Example


1. What is Spark Structured Streaming?
    Structured Streaming is a real-time stream processing engine in Apache Spark.
    Instead of processing batch data, it processes continuous data streams.

    Example:
        App logs
        Food delivery orders
        Payment transactions
        IoT sensors

    Think of data like water flowing in a river

    Batch processing -> Water stored in bucket
    Streaming -> water processed while flowing

Real-Time Pipeline Architecture
    Producer -> Kafka Topic -> Spark Streaming -> Data Lake / Dashboard

    Food App
    Order Event
    Kafka Topic
    Spark Streaming
    Live revenue dashboard

Hands-On    
    Step 1 - Start Kafka

        Start Kafka server: 
            bin\windows\kafka-server-start.bat config\kraft\server.properties

        Note: Keep the CMD running

    Step 2 - Create Kafka Topic
        bin\windows\kafka-topics.bat --create --topic orders_stream --bootstrap-server localhost:9092 --partitions 3 --replication-factor 1

    Step 3 - Start Kafka Producer
        bin\windows\kafka-console-producer.bat --topic orders_stream --bootstrap-server localhost:9092

        > Send messages:
            101,Mumbai,450
            102,Pune,320
            103,Mumbai,700
            104,Delhi,500

            Format:
            order_id,city,amount


    Step 4 — PySpark Streaming Code

        Create file:
        spark_kafka_stream.py    

        from pyspark.sql import SparkSession
        from pyspark.sql.functions import split,col


        spark = SparkSession.builder \
                .appName("Kafka Spark Streaming Example") \
                .getOrCreate()

        spark.sparkContext.setLogLevel("ERROR")

        # Read stream from Kafka
        df = spark.readStream \
            .format("kafka") \
            .option("kafka.bootstrap.servers","localhost:9092") \
            .option("subscribe","orders_stream") \
            .load()    

        # Kafka value is binary -> convert to string
        data = df.selectExpr("CAST(value AS STRING)")

        # Split fields
        orders = data.select(
            split(col("value"),",").getItem(0).alias("order_id"),
            split(col("value"),",").getItem(1).alias("city"),
            split(col("value"),",").getItem(2).cast("int").alias("amount")
        )

        # Show streaming data
        query = orders.writeStream \
            .outputMode("append") \
            .format("console") \
            .start()

        query.awaitTermination()


Note:
    Make sure kafka server is running in one CMD window 
        bin\windows\kafka-server-start.bat config\server.properties
    
    Start Kafka Producer:
        bin\windows\kafka-console-producer.bat --topic orders_stream --bootstrap-server localhost:9092
        Send messages like:
            101,Delhi,500
            102,Mumbai,300
            103,Pune,700
        
Step 5 - Run Spark Streaming
    // spark-submit spark_kafka_stream.py            
    spark-submit --packages org.apache.spark:spark-sql-kafka-0-10_2.12:3.5.0 spark_kafka_stream.py

    Now send messages in Kafka producer.

        Output appears live:

        +--------+------+------+
        |order_id| city |amount|
        +--------+------+------+
        |101     |Mumbai|450   |
        |102     |Pune  |320   |
        |103     |Mumbai|700   |

        Real-time pipeline working        

