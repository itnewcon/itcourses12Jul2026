BIG DATA PERFORMANCE DAY
    Partitioning
    Repartition vs Coalesce
    Handling Large Files
    Performance Optimization Basics


    Partitioning + Performance Optimization

    How Spark splits data into partitions
    How to increase partitions → repartition()
    How to decrease partitions → coalesce()
    How to check partitions
    Why partitioning improves performance     


project.py

from pyspark.sql import SparkSession
from pyspark.sql.functions import col

spark = SparkSession.builder \
    .appName("Day7 Partition Performance") \
    .getOrCreate()

print("Spark Session Started")

'''
1, Mumbai,10
2, Delhi, 20
3, Bengalore, 30
4, Pune, 40

Creating DataFrame
Checking partitions
Repartition()
Coalesce()
Partitioning by column
Filtering data
Writing partitioned files
Spark performance concepts

'''

data = []
cities = ["Pune", "Mumbai", "Delhi", "Bangalore"]

# Generate 1000 Records 1 to 1000
for i in range(1, 1001):
    data.append((
        i,
        cities[i % 4],
        i * 10
    ))

columns = ["order_id", "city", "amount"]

df = spark.createDataFrame(data, columns)

print("\nSample Data:")
df.show(5)

# df.rdd ? dataframe Converts to RDD then getNumPartitions returns partitions count
print("\nDefault Partitions:")
print(df.rdd.getNumPartitions())


# 1000 records split into chunks
# P1 -> 1 to 250 rows
# P2 -> 250 rows

print("\nRepartition to 8 partitions")

# increase partitions
# decrease partitions
# causes shuffle

df_repartitioned = df.repartition(8)

print("Partitions After Repartition:")
print(df_repartitioned.rdd.getNumPartitions())


# Coalesce ? merge partitions
# less expensive than repartition
print("\nCoalesce to 2 partitions")

df_coalesced = df_repartitioned.coalesce(2)

print("Partitions After Coalesce:")
print(df_coalesced.rdd.getNumPartitions())


# Group same City together
# useful for Joins
print("\nRepartition By City")

df_city_partitioned = df.repartition("city")

print("City Partition Count:")
print(df_city_partitioned.rdd.getNumPartitions())


filtered_df = df.filter(col("amount") > 5000)

print("\nFiltered Data (amount > 5000):")
filtered_df.show(5)

print("\nWriting Partitioned Data By City")

df.write \
    .mode("overwrite") \
    .partitionBy("city") \
    .csv("output/day7_partitioned_orders")

print("Partitioned Data Written")

'''
output/
└── day7_partitioned_orders/
    ├── city=Mumbai/
    │      part-00000.csv
    │
    ├── city=Delhi/
    │      part-00000.csv
    │
    ├── city=Pune/
    │      part-00000.csv
    │
    └── city=Bangalore/
           part-00000.csv

This is called Physical Partitioning on Disk.           
'''

df.limit(5).show()


spark.stop()
print("Spark Session Stopped")


What is Partition?
    Spark splits data into chunks
    Each chunk processed in parallel

    More partitions = More parallel processing

repartition()
    df.repartition(8)
    Increases partitions
    Used before heavy processing


coalesce()
    df.coalesce(2)
    Decreases partitions
    Used before writing files

Q1: repartition vs coalesce?

    Repartition → Increase partitions, shuffle
    Coalesce → Decrease partitions, no shuffle

Q2: Why partition data?
    Parallel processing
    Faster queries
    Optimized storage    

Q3: What happens if partitions too high?
    Too many small tasks
    Overhead increases
