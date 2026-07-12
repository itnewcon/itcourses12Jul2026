# =========================================
# Day-5 Mini ETL Project (Swiggy Style)
# =========================================

from pyspark.sql import SparkSession
from pyspark.sql.functions import col, sum, dense_rank
from pyspark.sql.window import Window

# -----------------------------------------
# 1. Create Spark Session
# -----------------------------------------
spark = SparkSession.builder \
    .appName("Day5 Mini ETL Project") \
    .getOrCreate()

print("Spark Session Started")

# -----------------------------------------
# 2. Read Orders Data
# -----------------------------------------
orders_df = spark.read \
    .option("header", True) \
    .option("inferSchema", True) \
    .csv("data/orders.csv")

print("\nOrders Data:")
orders_df.show()

# -----------------------------------------
# 3. Read Customers Data
# -----------------------------------------
customers_df = spark.read \
    .option("header", True) \
    .option("inferSchema", True) \
    .csv("data/customers.csv")

print("\nCustomers Data:")
customers_df.show()

# -----------------------------------------
# 4. Remove Duplicate Orders
# -----------------------------------------
orders_dedup = orders_df.dropDuplicates(["order_id"])

print("\nAfter Removing Duplicates:")
orders_dedup.show()

# -----------------------------------------
# 5. Join Orders with Customers (LEFT JOIN)
# -----------------------------------------
orders_enriched = orders_dedup.join(
    customers_df,
    on="customer_id",
    how="left"
)

print("\nEnriched Orders Data:")
orders_enriched.show()

# -----------------------------------------
# 6. Latest Order per Customer (Window)
# -----------------------------------------
window_spec = Window.partitionBy("customer_id") \
    .orderBy(col("order_date").desc())

latest_orders = orders_enriched.withColumn(
    "rank",
    dense_rank().over(window_spec)
).filter(col("rank") == 1)

print("\nLatest Order per Customer:")
latest_orders.show()

# -----------------------------------------
# 7. Total Spending per Customer
# -----------------------------------------
total_spending = orders_enriched.groupBy(
    "customer_id", "customer_name"
).agg(
    sum("amount").alias("total_spent")
)

print("\nTotal Spending per Customer:")
total_spending.show()

# -----------------------------------------
# 8. Save Clean Data (LOAD Step)
# -----------------------------------------
latest_orders.write \
    .mode("overwrite") \
    .csv("output/latest_orders")

total_spending.write \
    .mode("overwrite") \
    .csv("output/customer_spending")

print("\nData Written to output folder")

# -----------------------------------------
# 9. Stop Spark
# -----------------------------------------
spark.stop()
print("Spark Session Stopped")
