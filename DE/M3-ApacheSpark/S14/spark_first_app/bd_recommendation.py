# Recommendation System using Spark ALS

from pyspark.sql import SparkSession
from pyspark.ml.recommendation import ALS

# Step 1: Start Spark
spark = SparkSession.builder \
    .appName("RecommendationSystem") \
    .getOrCreate()

# Step 2: Load Data
df = spark.read.csv(
    "movies_ratings.csv",
    header=True,
    inferSchema=True
)

df.show()

# Step 3: Train ALS Model
als = ALS(
    userCol="userId",
    itemCol="movieId",
    ratingCol="rating",
    coldStartStrategy="drop"
)

model = als.fit(df)

print("Model trained successfully")

# Step 4: Generate Recommendations
user_recs = model.recommendForAllUsers(2)

user_recs.show(truncate=False)

# Step 5: Stop Spark
spark.stop()