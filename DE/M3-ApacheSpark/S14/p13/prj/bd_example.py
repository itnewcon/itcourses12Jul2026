from pyspark.sql import SparkSession
from pyspark.sql.functions import col

spark = SparkSession.builder \
    .appName("Food Delivery Pipeline Project") \
    .getOrCreate()

print(" Spark Session Started")

df = spark.read.csv("students.csv",header=True, inferSchema=True)

print("Raw Data Loaded")
df.show()

# Handle Missing Values
df = df.fillna({"age":21})
df.show()

# Remove duplicates
df = df.dropDuplicates()
df.show()

print("Now the dataset is clean and ready for machine learning.")
spark.stop()