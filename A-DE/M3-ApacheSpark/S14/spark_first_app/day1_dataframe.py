import os
import sys

os.environ["PYSPARK_PYTHON"] = sys.executable
os.environ["PYSPARK_DRIVER_PYTHON"] = sys.executable

print("===>",sys.executable)
from pyspark.sql import SparkSession
    # SparkSession ? is the entry point to using Spark with PySpark
        # it allows us to create DataFrame, Run SparkSQL, Manage the Spark application
        # Every PySpark program starts by creating a SparkSession.

# Create Spark Session
    # SparkSession.builder ? starts building a Spark session configuration
    # .appName ? Sets the name of your Spark application, name appears in Spark UI, Logs
    # .getOrCreate() ? If a Spark session already exists → reuse it. -> Otherwise → create a new one.
    # spark = ? The result is stored in the variable spark.
    
spark = SparkSession.builder \
    .appName("VS Code First PySpark App") \
    .getOrCreate()  

# 3. Create Sample Data
    # list of [  ]  of 3 tuples  ()
    # Each tuple represents one row of data:
        # id → integer
        # name → string
        # score → integer

data = [
    (1, "Vishal", 90),
    (2, "Amit", 85),
    (3, "Neha", 95)
]

# Define Column Names
columns = ["id", "name", "score"]

# Create a Spark DataFrame
    # converts your data into Spark DataFrame
    # A Spark DataFrame is:
      #  Distributed
      #  Immutable
      #  Similar to a table in a database or a Pandas DataFrame

df = spark.createDataFrame(data, columns)

# Display the DataFrame
 # shows default 20 rows

df.show()

'''
id      name    score
1       Vishal  90
2       Amit    85
3       Neha    95
'''

# Stop session
spark.stop()

'''
Shuts down the Spark session.
Frees:
    Memory
    CPU resources
    Good practice to always stop Spark when your job is done.
'''

