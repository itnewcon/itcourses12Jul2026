from pyspark.sql import SparkSession
from pyspark.sql.functions import col
    
spark = SparkSession.builder \
    .appName("Real-Time Log Processing") \
    .getOrCreate()  

spark.sparkContext.setLogLevel("ERROR")

# Read from Kafka
df = spark.readStream \
        .format("kafka") \
        .option("kafka.bootstrap.servers", "localhost:9092") \
        .option("subscribe","logs") \
        .load()
logs = df.selectExpr("CAST(value AS STRING)")

# Filter Error Logs
error_logs = logs.filter(col("value").contains("ERROR"))

# Output
query = error_logs.writeStream \
        .outputMode("append") \
        .format("console") \
        .start()

query.awaitTermination()


#Run: spark-submit streaming_app.py
