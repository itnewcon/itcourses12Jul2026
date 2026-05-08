from pyspark.sql import SparkSession
    
spark = SparkSession.builder \
    .appName("VS Code First PySpark App") \
    .getOrCreate()  

data = [
    (1, "Vishal", 90),
    (2, "Amit", 85),
    (3, "Neha", 95)
]

columns = ["id", "name", "score"]

df = spark.createDataFrame(data, columns)
df.show()

spark.stop()
