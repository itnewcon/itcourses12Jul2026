from pyspark.sql import SparkSession
from pyspark.sql.functions import col

spark = SparkSession.builder \
    .appName("Food Delivery Pipeline Project") \
    .getOrCreate()
print(" Spark Session Started")

df = spark.read.csv("orders.csv",header=True, inferSchema=True)

print("Raw Data Loaded")
df.show()

print("Removing NULL Records")
df_clean = df.dropna()

print("Removing Duplicate Orders")
df_clean = df_clean.dropDuplicates(["order_id"])

df_clean.show()


# Data Transformation
df_transformed = df_clean.withColumn(
    "amount_with_gst",
    col("amount")* 1.05
)
df_transformed.show()



# Business KPI
# Revenue per City
print("Revenue per City")

revenue_df = df_transformed.groupBy("city") \
    .sum("amount_with_gst") \
    .withColumnRenamed("sum(amount_with_gst)", "total_revenue")
revenue_df.show()



# Save Output
print("Saving output to..")
# revenue_df.write.mode("overwrite").parquet("output_revenue")
# revenue_df.write.mode("overwrite").parquet("file:///C:/vat/SW/CO/DE/M3/S14/p13/prj")
revenue_df.write.mode("overwrite").parquet("C:/vat/SW/CO/DE/M3/S14/P13/prj/output_revenue")
print("Pipeline Execution Completed")

spark.stop()