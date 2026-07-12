import os
import sys

os.environ["PYSPARK_PYTHON"] = sys.executable
os.environ["PYSPARK_DRIVER_PYTHON"] = sys.executable

from pyspark.sql import SparkSession
    # it helps us: Create DataFrame, Execute Spark SQL, SPark application
def main():
        # application Name
        # run spark on local machine, use all CPU cores available
        # get or create
    spark = (
        SparkSession.builder
        .appName("FirstSparkApp")
        .master("local[*]")
        .getOrCreate()
    )

    data = [ ("Alice",32), ("John",31), ("Mike",30) ]
    df = spark.createDataFrame(data, ["name","age"])  # df = pd.read_csv("")
    df.show()

    spark.stop()

if __name__=="__main__":
    main()
