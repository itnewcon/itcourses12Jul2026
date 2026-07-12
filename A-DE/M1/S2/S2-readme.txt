Session 2 - Data Types, Formats and Storage
    In Session 1, We understood:    
        What is Data Engineering ?
        What Data Engineers do ?
        Why companies need Data Engineers ?
        Data Engineering Lifecycle

    Now today we go deeper into: 
        How data looks, 
        Different types of data,
        how it is stored, 
        and different file formats used in industry
        how we work with it, compression, partition, schema evolution

    These concepts are the foundation of Big Data technologies like:
        Hadoop
        Spark
        Hive
        Kafka
        Databricks

    Without understanding data formats and storage, working with Big Data becomes difficult.


    Every day data comes from:
        Websites
        Mobile apps
        Sensors
        Banks
        Social Media
        Emails

        Does all this data look like an excel sheet ? No

        Some data is in tables
        Some data is in JSON 
            {
                "name":"Nishitha",
                "email":""
            }
        Some data is images, videos, audio

        therefore before processing data, a Data Engineer must understand:
            What type of data am I dealing with ?



Let me ask: Does all data look like Excel tables ? No - data comes in different formats.
3 major categories of data

Part 1 - Types of Data
    Data is of 3 types

    1. Structured Data
        Organized in rows and columns
        Easy to store in databases
        It follows a fixed structure
        It contains:
            Rows
            Columns

        Example:
            Excel Sheet
                mp ID	Name	Salary
                101	    Rahul	50000
                102	    Amit	60000
            SQL tables
            MySQL tables
            Oracle tables
            PostgreSQL tables
            Excel sheets
            CSV files
    
        Why Structured Data is Easy ?
            Show employees with salary greater than 50,000
            SQL can easily answer
                SELECT *
                FROM employees
                WHERE salary > 50000;

            Because data sructure is already defined

            Example:
                Banking systems store:
                Customer records
                Transactions
                Account details    


    2. Semi-Structured Data
        Not strict table format
        Has structure (keys, tags)
        but has no rows and columns
            {
                name:"",
                age:20
            },
            {
                name:"",
                age:20,
                email:""
            }

        This data contains keys and values
        but it is not arranged like a table.

        Example:
            JSON
                {
                    "name":"Rahul",
                    "age":25,
                    "city":"Pune"
                }
            XML

        Why Semi-Structured ?
            because:
                Structure exists
                But structure is flexible

        Examples
            JSON
            XML
            API responses
            MongoDB documents

        Whenever you use:
            Amazon
            Flipkart
            Facebook
            Instagram

            Most APIs return JSON.


    3. Unstructured Data
        This data has no predefined structure.
            No rows.
            No columns.
            No keys.

        No Fixed Format

        Example 
            Images
            Videos
            Emails
        

        A photo stored on your phone.

        Can you query it using SQL? No.
        Because there are no rows and columns.

    Which type is easiest to analyze ? Structured

Part 2 - Data Formats
    Now let's see how data is stored in files
    CSV (comma separated values)
        Simple text format
        Rows separated by commas

        Example: students.csv
            id,name,city
            1,Rahul,Pune

    JSON
        Key-Value format
            {
                "id":1,
                "name":"Rahul"
            }

    AVRO
        {
            "type": ,
            "name:"",
            "fields": [
                {
                    "name":std_id,
                    "type":"int"
                }
            ]
        }
        Row-based binary format
        Used in streaming (Kafka)



        AVRO

            Avro is a binary format.

            It is developed by Apache.

            Example Schema

            {
            "type":"record",
            "name":"Student",
            "fields":[
            {
                "name":"std_id",
                "type":"int"
            }
            ]
            }
            Why Use Avro?

            Stores:

            Data
            Schema

            Together.

            Used In
            Kafka
            Streaming systems
            Event-driven architecture
            Benefits

            Compact.

            Fast serialization.

            Supports schema evolution.


    PARQUET
        emp_id   name  department  salary

        Column-based format
        Highly compressed
        Fast for analytics

            Column-Based Storage
            emp_id:
            101
            102
            103

            name:
            Rahul
            Amit
            Priya

            salary:
            50000
            60000
            70000


    ORC
        Similar to PARQUET
        Optimized for big data


    Comparison:
        Format	    Best For
        CSV	        Simple data
        JSON	    Semi-structured
        Parquet	    Big data analytics
        Avro	    Streaming   

    Which format is best for big data ?
        Parquet

Part 3 - Schema Evolution
    Schema means:
        Structure of data

    Problem
        Data structure changes over time

        Example
            old: id, name   

            new: id, name, email


    Schema Evolution
        Ability to handle changes

        Used in
            Parquet
            Avro
    Why Schema Evolution is needed ?
        Data changes over time.

Part 4 - Compression and Partitioning
    Compression
        Reduce File Size

        Example:
            Zip file

    Benefits:
        Less storage
        Faster processing

    Partitioning
        Divide data into parts

    Example:
        sales/year-2024/month=01
        sales/year=2024/month=02

    Benefits    
        Faster queries
        Less data scan

    Why Partitioning is important ? faster queries

Part 5 - Hands-On
    Task 1 - Explore CSV

        Open any CSV in Excel / VSCode
        Observe:
            rows
            columns
    
    Task 2 - Explore JSON
        Open JSON file
            {
                "emp_id": 101,
                "name": "Rahul",
                "department": "IT",
                "salary": 65000,
                "address":{
                    "":"",
                    "":"",
                    "":""
                }
            }
        Observe:
            Key-value
            Nested structure

    Task 3 - Compare Formats
        CSV vs JSON

    Task 4 - Advanced
        Local CSV in Python or SQL

            import pandas as pd

            df = pd.read_csv("sales.csv")
            print(df.head())


            SQL:
                create table employees(
                    emp_id INT PRIMARY KEY AUTO_INCREMENT,
                    name VARCHAR(20),
                    salary INT
                )


    Take any dataset (Kaggle datasets - google )
        Type of data ?
        Format ?
        Structured or not ?

What file formats are commonly used in Data Engineering?

Common formats include CSV, JSON, Parquet, Avro, ORC, XML, 
Excel, and database tables. CSV is used for tabular data, 
JSON for APIs, Parquet for analytics, 
and Avro for streaming systems like Kafka.


INTERVIEW QUESTIONS
    Q1 Types of data?
        Structured, Semi, Unstructured

    Q2 CSV vs JSON?
        Table vs Key-value

    Q3 What is Parquet?
        Column-based format

    Q4 Schema evolution?
        Structure change handling

    Q5 Why partitioning?
        Faster queries                       

Today we learned:
    Data types
    File formats
    Schema evolution
    Compression
    Partitioning
