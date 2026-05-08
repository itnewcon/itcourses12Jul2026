from pyspark.sql import SparkSession

spark = SparkSession.builder \
        .appName("First PySpark Demo") \
        .master("local[*]") \
        .getOrCreate()
#[] - list (mutable) - it can grow
#() - tuple (immutable) - it can not grow
data = [
        (1,"Vishal","Data Engineer"),
        (2,"Harinath","Data Analyst"),
        (3,"Shyam","Azure Developer")
       ]

columns = ["id","name","role"]

df = spark.createDataFrame(data,columns)

df.show()

spark.stop()

