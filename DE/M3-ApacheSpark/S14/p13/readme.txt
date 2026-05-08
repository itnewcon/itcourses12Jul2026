Case Study — Swiggy

These companies process millions of transactions daily

Data Type	    Example
Orders	        User placed order
Payments	    Payment success / failure
Delivery Logs	Rider pickup / delivered
Location Data	GPS streaming
App Clickstream	User browsing behavior

Data Volumne:
    GB per hour
    TB per day
    PB per year


Normal Python / Pandas won't work
Distributed PySpark use it.

Complete Data Pipeline Flow

Data Source -> Ingestion -> Processing -> Storage -> Analytics -> Dashboard

Data Sources
    Structured Data
        Orders Database
        User Database
        Payment Tables

    Semi-Structured
        JSON Logs
        API Responses

    streaming  
        Kafka Events
        GPS Streams


Data Ingestion Layer
    Kafka
    API Pull
    Batch Upload
    Log Collectors

    Example:
        Swiggy order JSON
            {
                order_id : 101
                user_id: 40
                amount: 500
                restaurant: Dominos
                city: pune
                
            }    

Processing Layer
    Data Cleaning
    Duplication
    Data Transformation
    Aggregations
    Business Rules

# Load Raw Data
df = spark.read_json("orders.json")

# Data Cleaning
df = df.dropna()
df = df.dropDuplicates(["order_id"])

from pyspark.sql.functions import col
df = df.withColumn("amount with tax", col("amount")* 1.05)

#give revenue city wise
df.groupBy("city").sum("amount").show()

#Storage Layer
    Data Lake  Raw + processed Storage
    Data Warehouse  Reporting
    Cloud Storage   Scalable Backup

    AWS S3
    SnowFlake
    Azure Data Lake

#Analytics Layer`
    Business Team
    Operations Team 
    Finance Team

    PowerBI
    Tableu
    Looker

Business Problems Solved
    Which city generates highest revenue?
    Which restaurant gets max orders
    Peak order time
    Delivery delay analysis

User place order -> Event goes to Kafka -> PySpark streaming processes -> updates dashboard instantly

Mobile App / Website

API / Kafka Streams

PySpark Processing 

Data Lake

BI Dashboard














