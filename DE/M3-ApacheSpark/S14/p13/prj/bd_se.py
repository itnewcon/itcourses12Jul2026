from pyspark.sql import SparkSession
from pyspark.sql.functions import col

spark = SparkSession.builder \
    .appName("MLPipeline") \
    .getOrCreate()

print(" Spark Session Started")

df = spark.read.csv("newstd.csv",header=True, inferSchema=True)

print("Raw Data Loaded")
df.show()

# Step 4 – Combine Features
from pyspark.ml.feature import VectorAssembler

assembler = VectorAssembler(
    inputCols=["age","marks"],
    outputCol="features"
)
df = assembler.transform(df)
train_df, test_df = df.randomSplit([0.8,0.2])

from pyspark.ml.classification import LogisticRegression

lr = LogisticRegression(
    featuresCol="features",
    labelCol="passed"
)

model = lr.fit(train_df)

predictions = model.transform(test_df)
predictions.show()


spark.stop()
