from pyspark.sql import SparkSession

spark = SparkSession.builder \
    .appName("CustomerPurchasePrediction") \
    .getOrCreate()

df = spark.read.csv(
    "cust_pur.csv",
    header=True,
    inferSchema=True
)

print("Original Dataset")
df.show()

from pyspark.ml.feature import VectorAssembler

assembler = VectorAssembler(
    inputCols=["age","salary"],
    outputCol="features"
)

df = assembler.transform(df)
data = df.select("features","bought")

train_data, test_data = data.randomSplit([0.8,0.2])

from pyspark.ml.classification import DecisionTreeClassifier

dt = DecisionTreeClassifier(
    featuresCol="features",
    labelCol="bought"
)

model = dt.fit(train_data)

predictions = model.transform(test_data)
predictions.show()


spark.stop()
