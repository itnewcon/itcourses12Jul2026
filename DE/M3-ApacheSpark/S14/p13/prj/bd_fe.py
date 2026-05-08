from pyspark.sql import SparkSession
from pyspark.sql.functions import col

# First we create a Spark Session
spark = SparkSession.builder \
    .appName("MLPipeline") \
    .getOrCreate()

print(" Spark Session Started")

df = spark.read.csv("std.csv",header=True, inferSchema=True)

print("Raw Data Loaded")
df.show()

# Step 3 – Convert Category to Number
from pyspark.ml.feature import StringIndexer
indexer = StringIndexer(inputCol="city", outputCol="city_index")

# Step 4 – Combine Features
from pyspark.ml.feature import VectorAssembler

assembler = VectorAssembler(
    inputCols=["age","marks","city_index"],
    outputCol="features"
)

# Step 5 – Build Pipeline
from pyspark.ml import Pipeline

pipeline = Pipeline(stages=[indexer, assembler])
model = pipeline.fit(df)

df_transformed = model.transform(df)
df_transformed.show()

spark.stop()
