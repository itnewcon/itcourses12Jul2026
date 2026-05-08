Clustering K-Means

    Till now, we worked on classification where we had labels (0/1)
    Today, we learn Clustering, where there are no labels.

Part 1 - Unsupervised Learning
    ML has 2 main types:
        1 Supervised Learning
            Data has labels
            bought/ not bought
        
        2 Unsupervised Learning
            Data has no labels
            Model finds patterns automatically

    Suppose you own a shopping mall.
    You have customer data:
        Age
        Salary

    But you don't know who is VIP or regular customer

    K-Means will automatically group them

    This is called:
        Customer Segmentation

Part 2 – K-Means Algorithm Concept
    K-Means = Grouping similar data points into clusters

    How K-Means Works:
        Step 1: Choose Key  
            Number of clusters ( 2 or 3 )

        Step 2: Initialize Centroids
            Pick K random points

        Step 3: Assign Points
            Each data point goes to nearest centroid

        Step 4: Update Centroid
            Recalculate center of clusters

        Step 5: Repeat
            Until clusters don't change

    Example:
        Students marks:
            10, 12, 15, 80, 85, 90

            K = 2

        Clusters:
            Low Marks -> [10,12,15]
            High Marks -> [80, 85, 90 ]

        K-Means groups similar values together


Part 3 - Choosing Optimal K ( Elbow Method )
    How do we know the correct number of clusters ?

    Use Elbow Method

        We calculate:
            WCSS (Within Cluster Sum of Squares)
                Measures distance within cluster
                Lower value = better clustering
            
        Elbow Graph
            X-axis -> Number of clusters (K)
            Y-axis -> WCSS

            Graph shape:
                |
                |\
                | \
                |  \__
                |     \__
                |
                +----------------
                1  2  3  4  5

            The bend (elbow) = optimal K

            Where improvement slows → choose that K

Part 4 - K Means in Spark
    We use: 
        Apache Spark
        Apache Spark MLib

   Step 1 - Start Spark
        from pyspark.sql import SparkSession
        spark = SparkSession.builder.appName("KMeansExample").getOrCreate()            

    Step 2 - Load Data
        df = spark.read.csv("customer_purchase.csv", header=True, inferSchema=True)
        df.show()

    Step 3 - Feature Vector
        from pyspark.ml.feature import VectorAssembler

        assembler = VectorAssembler(
            inputCols = ["age","salary"],
            outputCol = "features"
        )

        data = assembler.transform(df)
        data = data.select("features")

    Step 4 = Train K-Means Model
        from pyspark.ml.clustering import KMeans
        kmeans = Kmeans(k=2, featuresCol="features")
        model = kmeans.fit(data)

    Step 5 - Predictions (Cluster Assignment)
        predictions = model.transform(data)
        predictions.show()

    

Create a Folder - Project Folder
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

features = input data
prediction = cluster number
cluster center = average of cluster

K-Means automatically groups customers into similar segments — without knowing labels



1. K-Means belongs to which type of learning?
A) Supervised Learning
B) Unsupervised Learning
C) Reinforcement Learning
D) Deep Learning

2. In K-Means, what does “K” represent?
A) Number of features
B) Number of clusters
C) Number of rows
D) Number of models

3. K-Means is mainly used for:
A) Classification
B) Regression
C) Clustering
D) Sorting

4. K-Means requires:
A) Labeled data
B) Unlabeled data
C) Image data only
D) Text data only

5. What is a centroid in K-Means?
A) Data point
B) Cluster center
C) Output label
D) Feature vector

6. Initial centroids are:
A) Fixed
B) Randomly selected
C) Always zero
D) Predefined

7. K-Means groups data based on:
A) Color
B) Distance (similarity)
C) Time
D) Order

8. Which distance is commonly used in K-Means?
A) Manhattan Distance
B) Euclidean Distance
C) Hamming Distance
D) Cosine Similarity

9. What happens after assigning points to clusters?
A) Stop
B) Delete data
C) Recalculate centroids
D) Change dataset

10. K-Means algorithm stops when:
A) Data increases
B) Clusters stop changing
C) Memory is full
D) Time ends

11. What is WCSS?
A) Total data size
B) Distance within clusters
C) Number of clusters
D) Data type

12. Lower WCSS indicates:
A) Poor clustering
B) Better clustering
C) More clusters
D) Less data

13. Elbow Method is used to:
A) Clean data
B) Select features
C) Find optimal K
D) Train model

14. In Elbow Method, we plot:
A) Accuracy vs Time
B) K vs WCSS
C) Data vs Features
D) Loss vs Epoch

15. The “elbow point” represents:
A) Maximum error
B) Minimum data
C) Optimal number of clusters
D) Random value

16. K-Means is sensitive to:
A) Labels
B) Initial centroid selection
C) Dataset size
D) File format

17. K-Means works best with:
A) Non-numeric data
B) Numeric data
C) Text data
D) Images only

18. K-Means cannot handle:
A) Large datasets
B) Distributed systems
C) Non-linear cluster shapes
D) Numeric values

19. In Spark, K-Means is available in:
A) Spark SQL
B) Spark Core
C) MLlib
D) Hadoop

20. Output of K-Means is:
A) Labels with probabilities
B) Cluster assignments
C) Regression values
D) Sorted data