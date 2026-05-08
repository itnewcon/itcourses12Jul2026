Recommendation System
    Today we will learn how apps like Netflix, Amazon, and YouTube recommend movies
    and products to users.

Part 1 - Introduction to Recommendation Systems.
    A Recommendation System suggests:
        Movies
        Products
        Songs
    
    based on user behavior

    Real-Life Examples:
        Netflix - "Recommended for you"
        Amazon - "Customers also bought"
        YouTube - "Suggested Videos"

    Goal
        Help users find relevant items
        Increase engagement and sales


Part 2 - Types of Recommendation Systems
    Content-Based Filtering
        Recommends items similar to what user liked before

        Example:
            User likes:
                Action movies
            System recommends:
                More Action Movies

        How it works:
            Uses item features
            Example:
                Category

    Collaborative Filtering
        Recommends based on similar users

        Example:
            User A and User B like same movies
            If user A watches a new movie -> recommend to User B

        Key Idea:
            Users with similar behavior like similar items

        Difference Table
        Feature	        Content-Based	    Collaborative
        Based on	    Item features	    User behavior
        Needs data	    Item info	        User interactions
        Example	        Same genre	        Similar users        


Part 3 - Matrix Factorization
    In real systems, we use:
        Matrix Factorization

    Concept:

        We create a matrix:

        User    Movie1      Movie2      Movie3
        U1	    5	        ?	        3
        U2	    ?	        4	        ?

    Problem:
        Missing Values ?
    
    Solution:
        Predict missing ratings using math

    Matrix Factorization
        Breaks large matrix into smaller matrices
        FInds hidden patterns

Part 4 - ALS Algorithm in Spark
    We use:
        Apache Spark
        Apache Spark MLlib

    What is ALS ?
        ALS = Alternatinv Least Squares

    Used for Collaborative filtering
    Predicts missing ratings
    Works well on big data


Part 5 - Implementing Recommendation System

Dataset (movies_ratings.csv)
userId,movieId,rating
1,101,5
1,102,3
2,101,4
2,103,5
3,102,4
3,103,3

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
    userCol = "userId",
    itemCol = "movieId",
    ratingCol = "rating",
    coldStartStrategy = "drop"
)

model = als.fit(df)
print("Model trained Successfully")

# Step 4: Generate Recommendations
user_recs = model.recommendForAllUsers(2)
user_recs.show(truncate=False)

# Step 5: Stop Spark
spark.stop()

1. A Recommendation System is used to:
A) Store data
B) Suggest items to users
C) Delete data
D) Encrypt data

2. Which of the following is a real-world example of a recommendation system?
A) Calculator
B) Text editor
C) Online shopping suggestions
D) File manager

3. Recommendation systems are widely used in:
A) Gaming only
B) Networking only
C) E-commerce and streaming platforms
D) Operating systems

4. Content-based filtering recommends items based on:
A) Random selection
B) User’s past preferences
C) Database size
D) Network speed

5. Collaborative filtering recommends items based on:
A) Item price
B) Similar users’ behavior
C) File size
D) Storage space

6. Which of the following is an example of content-based filtering?
A) Recommending action movies to action movie lovers
B) Recommending random movies
C) Sorting movies alphabetically
D) Deleting movies

7. Which is an example of collaborative filtering?
A) Same genre recommendation
B) Recommendations based on similar users
C) Sorting items
D) Filtering duplicates

8. What is the main input in collaborative filtering?
A) User interaction data
B) Network logs
C) Hardware details
D) OS version

9. Matrix Factorization is used to:
A) Increase data size
B) Predict missing values
C) Delete data
D) Sort data

10. In a user-item matrix, missing values represent:
A) Errors
B) Unknown ratings
C) Duplicates
D) Null values only




11. ALS stands for:

A) Automatic Learning System
B) Alternating Least Squares
C) Advanced Linear System
D) Algorithm Learning Structure

12. ALS is mainly used for:
A) Classification
B) Clustering
C) Recommendation systems
D) Sorting

13. ALS works best with:
A) Small datasets
B) Image data
C) Large-scale data
D) Text data only

14. In Spark, ALS belongs to:
A) Spark SQL
B) Spark Core
C) MLlib
D) Hadoop

15. The output of a recommendation system is:
A) Cluster number
B) Predicted rating or recommended items
C) Sorted list
D) Graph

16. Cold start problem occurs when:
A) System is slow
B) New user or item has no data
C) Data is large
D) Network fails

17. Content-based filtering requires:
A) User similarity
B) Item features
C) Cluster centers
D) Labels

18. Collaborative filtering requires:
A) Item categories
B) User ratings/interactions
C) File formats
D) Data cleaning

19. Recommendation systems improve:
A) System memory
B) User experience
C) File storage
D) Network speed

20. Which of the following is TRUE?
A) Recommendation systems cannot predict missing values
B) ALS is used for classification
C) Recommendation systems suggest relevant items
D) Collaborative filtering uses only item features










































