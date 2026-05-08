from pyspark.sql import SparkSession
from pyspark.sql.functions import col

# Create Spark session
spark = SparkSession.builder \
    .appName("Log Processing App") \
    .config("spark.jars.packages",
            "org.apache.spark:spark-sql-kafka-0-10_2.12:3.5.0") \
    .getOrCreate()

spark.sparkContext.setLogLevel("ERROR")

# Read data from Kafka
df = spark.readStream \
    .format("kafka") \
    .option("kafka.bootstrap.servers","localhost:9092") \
    .option("subscribe","logs") \
    .load()

# Convert data to string
logs = df.selectExpr("CAST(value AS STRING)")

# Filter only ERROR logs
error_logs = logs.filter(col("value").contains("ERROR"))

# Show output
query = error_logs.writeStream \
    .outputMode("append") \
    .format("console") \
    .start()

query.awaitTermination()