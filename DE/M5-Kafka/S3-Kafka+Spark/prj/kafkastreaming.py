from pyspark.sql import SparkSession
from pyspark.sql.functions import split, col

spark = SparkSession.builder.appName("KafkaSparkStreaming").getOrCreate()

spark.sparkContext.setLogLevel("ERROR")

df = spark.readStream \
    .format("kafka") \
    .option("kafka.bootstrap.servers","localhost:9092") \
    .option("subscribe","orders_stream") \
    .load()

data = df.selectExpr("CAST(value AS STRING)")

orders = data.select(
    split(col("value"),",").getItem(0).alias("order_id"),
    split(col("value"),",").getItem(1).alias("city"),
    split(col("value"),",").getItem(2).cast("int").alias("amount")
)

query = orders.writeStream \
    .outputMode("append") \
    .format("console") \
    .start()

query.awaitTermination()