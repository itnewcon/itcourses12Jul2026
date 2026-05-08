End-to-End Big Data Project: Kafka + Spark + Snowflake
    This project is one of the most valuable portfolio projects for any aspiring 
    Data Engineer. 
    
    It demonstrates real-time data ingestion, stream processing, 
    cloud data warehousing, and analytics.

Project Objective
    Build a real-time e-commerce analytics pipeline that:
        Ingests live order data using Apache Kafka
        Processes streaming data using Apache Spark
        Stores processed data in Snowflake
        Enables real-time analytics and dashboards

Business Use Case
    An e-commerce company wants to monitor:
        Live sales
        Revenue trends
        Top-selling products
        Customer behavior
        Regional performance

    Traditional batch systems are too slow.
    Solution: Real-time streaming pipeline.

Architecture Overview
    Order Producer
        ↓
    Apache Kafka
        ↓
    Spark Structured Streaming
        ↓
    Snowflake
        ↓
    Power BI / Tableau

Technologies Used
    Apache Kafka
    Apache Spark
    Python
    Snowflake
    Docker
    Power BI / Tableau

Project Structure
    kafka-spark-snowflake/
    │
    ├── producer/
    │   └── order_producer.py
    │
    ├── spark/
    │   └── stream_processor.py
    │
    ├── sql/
    │   └── snowflake_setup.sql
    │
    ├── docker-compose.yml
    └── README.md

Step 1: Start Kafka Using Docker
    version: '3'
    services:
    zookeeper:
        image: confluentinc/cp-zookeeper:latest
        environment:
        ZOOKEEPER_CLIENT_PORT: 2181

    kafka:
        image: confluentinc/cp-kafka:latest
        ports:
        - "9092:9092"
        environment:
        KAFKA_ZOOKEEPER_CONNECT: zookeeper:2181
        KAFKA_ADVERTISED_LISTENERS: PLAINTEXT://localhost:9092

    Start services:
        docker-compose up -d

Step 2: Create Kafka Topic
    kafka-topics --create \
    --topic ecommerce-orders \
    --bootstrap-server localhost:9092 \
    --partitions 3 \
    --replication-factor 1

Step 3: Kafka Producer (Python)
    from kafka import KafkaProducer
    import json
    import time
    import random

    producer = KafkaProducer(
        bootstrap_servers='localhost:9092',
        value_serializer=lambda x: json.dumps(x).encode('utf-8')
    )

    products = ['Laptop', 'Mobile', 'Headphones', 'Shoes', 'Watch']
    cities = ['Mumbai', 'Pune', 'Delhi', 'Bangalore']

    while True:
        order = {
            "order_id": random.randint(1000, 9999),
            "customer_id": random.randint(1, 100),
            "product": random.choice(products),
            "city": random.choice(cities),
            "amount": random.randint(1000, 50000),
            "timestamp": time.strftime('%Y-%m-%d %H:%M:%S')
        }

        producer.send('ecommerce-orders', order)
        print(order)
        time.sleep(2)

Step 4: Snowflake Setup
    CREATE DATABASE ECOM_DB;
    CREATE SCHEMA STREAMING;

    CREATE OR REPLACE TABLE ORDERS (
        ORDER_ID INTEGER,
        CUSTOMER_ID INTEGER,
        PRODUCT STRING,
        CITY STRING,
        AMOUNT FLOAT,
        ORDER_TIME TIMESTAMP
    );

Step 5: Spark Structured Streaming
    from pyspark.sql import SparkSession
    from pyspark.sql.functions import *
    from pyspark.sql.types import *

    spark = SparkSession.builder \
        .appName("KafkaSparkSnowflake") \
        .getOrCreate()

    schema = StructType([
        StructField("order_id", IntegerType()),
        StructField("customer_id", IntegerType()),
        StructField("product", StringType()),
        StructField("city", StringType()),
        StructField("amount", DoubleType()),
        StructField("timestamp", StringType())
    ])

    df = spark.readStream \
        .format("kafka") \
        .option("kafka.bootstrap.servers", "localhost:9092") \
        .option("subscribe", "ecommerce-orders") \
        .load()

    json_df = df.selectExpr("CAST(value AS STRING)")

    parsed_df = json_df.select(
        from_json(col("value"), schema).alias("data")
    ).select("data.*")

Step 6: Data Transformation
    transformed_df = parsed_df \
        .withColumn("order_time", to_timestamp("timestamp")) \
        .withColumn("processing_time", current_timestamp())

Step 7: Write to Snowflake
    def write_to_snowflake(batch_df, batch_id):
        batch_df.write \
            .format("snowflake") \
            .options(**sfOptions) \
            .option("dbtable", "ORDERS") \
            .mode("append") \
            .save()

    query = transformed_df.writeStream \
        .foreachBatch(write_to_snowflake) \
        .start()

    query.awaitTermination()

Step 8: Snowflake Connection Properties
    sfOptions = {
        "sfURL": "<account>.snowflakecomputing.com",
        "sfUser": "<username>",
        "sfPassword": "<password>",
        "sfDatabase": "ECOM_DB",
        "sfSchema": "STREAMING",
        "sfWarehouse": "COMPUTE_WH"
    }

Step 9: Analytics Queries in Snowflake
    Total Revenue
    SELECT SUM(AMOUNT) AS TOTAL_REVENUE
    FROM ORDERS;
    Revenue by City
    SELECT
        CITY,
        SUM(AMOUNT) AS REVENUE
    FROM ORDERS
    GROUP BY CITY
    ORDER BY REVENUE DESC;
    Top Products
    SELECT
        PRODUCT,
        COUNT(*) AS TOTAL_ORDERS
    FROM ORDERS
    GROUP BY PRODUCT
    ORDER BY TOTAL_ORDERS DESC;

Step 10: Real-Time Dashboard
    Connect:
        Power BI
        Tableau
        Streamlit

        to Snowflake for live visualization.


Sample Business Metrics
    Orders per minute
    Revenue per city
    Average order value
    Top 5 products
    Peak shopping hours

Advanced Enhancements
    Add data quality checks
    Implement dead-letter queue
    Use Snowpipe for auto-ingestion
    Add Airflow orchestration
    Integrate dbt transformations

Production Best Practices
    Enable Kafka replication
    Use Spark checkpointing
    Secure Snowflake credentials
    Monitor lag and throughput
    Implement alerting

Interview Questions
    Q1: Why use Kafka?
    High-throughput distributed messaging.
    Q2: Why Spark Streaming?
    Real-time scalable processing.
    Q3: Why Snowflake?
    Cloud-native analytics warehouse.
    Q4: How does foreachBatch help?
    Writes each micro-batch reliably.
    Q5: What if Snowflake is down?
    Spark retries the batch.

Resume Project Description
    Built a real-time e-commerce analytics pipeline using Apache Kafka, 
    Spark Structured Streaming, and Snowflake. Processed live transaction data, 
    performed streaming transformations, and delivered real-time business insights 
    through Snowflake dashboards.

Skills Demonstrated
    Real-time Streaming
    Distributed Processing
    Cloud Data Warehousing
    ETL Pipeline Development
    Performance Optimization

Final Outcome
    This single project proves your ability to work with:
        Modern Data Engineering Stack
        Real-Time Pipelines
        Cloud Analytics Platforms
        Production-Grade Architectures

Exactly what top companies look for in Data Engineers.