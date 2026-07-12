Reading Files in PySpark

Learning Goal:
    Read CSV files into a PySpark DataFrame
    Read JSON files into a PySpark DataFrame
    Understand header options
    Understand schema inference
    Load external datasets into Spark
    Verify loaded data using DataFrame functions
    Prepare datasets for transformation and analysis


we learned:
    ✔ SparkSession
    ✔ Creating DataFrames
    ✔ show()
    ✔ printSchema()
    ✔ display()
    ✔ Student DataFrame Project

Yesterday we created DataFrames manually.
Today we will learn how to read real-world datasets from files.

Part 1 — Why Read External Files?
    in real projects, data is no typed manually

    Instead, data comes from:
        CSV files
        JSON files
        Excel files
        Databases
        APIs
        Cloud Storage
        Data Lakes

    PySpark allows us to load these files into DataFrames for processing.


Real Industry Example
    An online retail company stores daily sales in CSV files.

    Example:
    sales.csv
        sale_id,customer,product,amount
        1,Rahul,Laptop,55000
        2,Amit,Mouse,500
        3,Neha,Keyboard,1500

    Every morning, a PySpark job reads this file, cleans it, 
    and loads it into a Data Warehouse.

Part 2 — Reading CSV Files
    PySpark provides the read.csv() method.

    Basic Syntax
        df = spark.read.csv("path_to_file")

        However, this reads all columns as strings and 
        does not treat the first row as column names.

    Header Option
        if the first row contains, column names, use:
           df = spark.read.csv(
                "sales.csv",
                header=True
            )

    header=True
    Means:
        The first row contains column names.            

Infer Schema
    By default spark reads every column as String

    sale_id => String
    amount => String

    to automatically detect data types:
        df = spark.read.csv(
            "sales.csv",
            header=True,
            inferSchema=True
        )

What inferSchema Does
Spark examines the data.

Example:
    1
    2
    3
    Recognized as:
        Integer

    55000
    80000
    Recognized as:
        Integer

    Rahul
    Amit

    Recognized as:
        String

df = spark.read.csv(
    "/FileStore/sales.csv",
    header=True,
    inferSchema=True
)

df.show()      
df.printSchema()  


employees.csv
emp_id,name,department,salary
101,Rahul,IT,50000
102,Amit,HR,60000
103,Neha,Finance,70000


Part 3 — Reading JSON Files
    JSON (JavaScript Object Notation) is widely used for APIs and applications.
    Example:
        employees.json
            {"id":101,"name":"Rahul","salary":50000}
            {"id":102,"name":"Amit","salary":60000}
            {"id":103,"name":"Neha","salary":70000}

        Read JSON
            df = spark.read.json(
                "/FileStore/employees.json"
            )

            df.show()

        Output
            +---+-----+------+
            |id |name |salary|
            +---+-----+------+
            |101|Rahul|50000 |
            |102|Amit |60000 |
            |103|Neha |70000 |
            +---+-----+------+

        View Schema
            df.printSchema()

Hands-On 2
    Create: students.json
        {"id":1,"name":"Rahul","marks":85}
        {"id":2,"name":"Amit","marks":90}
        {"id":3,"name":"Neha","marks":75}

    Read it:
        df = spark.read.json(
            "/FileStore/students.json"
        )

        df.show()

        df.printSchema()