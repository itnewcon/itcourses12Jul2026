from pyspark.sql import SparkSession

def main():
    spark = (
        SparkSession.builder
        .appName("FirstSparkApp")
        .master("local[*]")
        .getOrCreate()
    )

    data = [("Alice",32), ("John",31),("Mike",30)]
    df = spark.createDataFrame(data, ["name","age"])  # df = pd.read_csv("")
    df.show()

    spark.stop()

if __name__=="__main__":
    main()