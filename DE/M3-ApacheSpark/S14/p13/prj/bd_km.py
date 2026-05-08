from pyspark.sql import SparkSession
from pyspark.ml.feature import VectorAssembler
from pyspark.ml.clustering import KMeans

spark = SparkSession.builder \
    .appName("CustomerPurchasePrediction") \
    .getOrCreate()


print("Spark Started")

# Step 2: Load Dataset
df = spark.read.csv(
    "customer_data.csv",
    header=True,
    inferSchema=True
)

print("Original Data:")
df.show()

# Step 3: Feature Engineering
assembler = VectorAssembler(
    inputCols=["age", "salary"],
    outputCol="features"
)

data = assembler.transform(df)

print("Feature Data:")
data.select("features").show()

# Step 4: Train K-Means Model
kmeans = KMeans(k=2, featuresCol="features")

model = kmeans.fit(data)

print("Model Trained Successfully")


# Step 5: Predictions
predictions = model.transform(data)

print("Clustered Data:")
predictions.select("features", "prediction").show()

# Step 6: Cluster Centers
print("Cluster Centers:")
centers = model.clusterCenters()

for i, center in enumerate(centers):
    print(f"Cluster {i}: {center}")


spark.stop()
