from pyspark.sql import SparkSession

spark = SparkSession.builder \
    .appName("CustomerPurchasePrediction") \
    .getOrCreate()

df = spark.read.csv(
    "customer_purchase.csv",
    header=True,
    inferSchema=True
)

print("Original Dataset")
df.show()


from pyspark.ml.feature import VectorAssembler

assembler = VectorAssembler(
    inputCols=["age", "salary"],
    outputCol="features"
)

data = assembler.transform(df)

data = data.select("features", "bought")

print("Dataset with Features")
data.show()

train_data, test_data = data.randomSplit([0.8, 0.2], seed=42)

print("Training Data Count:", train_data.count())
print("Testing Data Count:", test_data.count())

from pyspark.ml.classification import LogisticRegression

lr = LogisticRegression(
    featuresCol="features",
    labelCol="bought"
)

model = lr.fit(train_data)

print("Model Training Completed")

predictions = model.transform(test_data)

print("Predictions")
predictions.select(
    "features",
    "bought",
    "prediction",
    "probability"
).show()


from pyspark.ml.evaluation import BinaryClassificationEvaluator

evaluator = BinaryClassificationEvaluator(
    labelCol="bought"
)

accuracy = evaluator.evaluate(predictions)

print("Model Evaluation Score:", accuracy)

spark.stop()