Data Types, Formats and Storage
    In Session 1, We understood: What Data Engineers do

    Now today we go deeper into: How data looks, how it is stored, and how we work with it.

Let me ask: Does all data look like Excel tables ? No - data comes in different formats.

Part 1 - Types of Data
    Data is of 3 types

    1. Structured Data
        Organized in rows and columns
        Easy to store in databases

        Example:
            Excel Sheet
            SQL tables
    
    2. Semi-Structured Data
        Not strict table format
        Has structure (keys, tags)
            {
                name:"",
                age:20
            }
        Example:
            JSON
            XML

    3. Unstructured Data
        No Fixed Format

        Example 
            Images
            Videos
            Emails
        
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

    PARQUET
        emp_id   name  department  salary

        Column-based format
        Highly compressed
        Fast for analytics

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
