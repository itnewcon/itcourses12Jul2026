from pyspark.sql import SparkSession

# Create Spark Session
spark = SparkSession.builder \
    .appName("RDD Demo") \
    .master("local[*]") \
    .getOrCreate()

# Create RDD
numbers = [100, 200, 300, 400, 500]

numbers_rdd = spark.sparkContext.parallelize(numbers)

# Display all records
print("All Records:")
print(numbers_rdd.collect())

# Display count
print("\nCount:")
print(numbers_rdd.count())

# Display first element
print("\nFirst Element:")
print(numbers_rdd.first())

# Stop Spark
spark.stop()