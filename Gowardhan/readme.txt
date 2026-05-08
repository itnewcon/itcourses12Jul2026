
what modern DE looks like
what skills companies expect
how pipelines are built using Python and Spark
How Databrick is used in real companies

Learning Objectives

What DE is 
How ETL and ELT pipelines work
How Python and PySpark are used in pipelines
How Databricks processes big data

Introduction to DE
Python for Data Pipelines 
PySpark Transformations
Databricks Platform
Delta lake

What is DE ?
    In any company data comes from sources:
        Applications
        Databases
        CSV files
        IoT devices
        Websites
    
    But raw data cannot be used directly

    So a DE builds pipelines that:
        Extract the data
        Transform the data
        Store the data for analytics

    This process is called ETL or ELT pipeline

    Data Sources -> Azure Data Factory -> Data Lake Storage -> Databricks Processing 
    -> Delta Tables -> P BI Dashboard

    DE build the foundation for analytics and AI systems


Programming Language
    Python

Distributed Processing
    PySpark
        Java JDK 17
        Apache Spark

    Cloud Data Platform
        Databricks

    Storage Layer
        Delta Lake
    
    Orechestration
        ADF

    Visualization
        PowerBI


Module 1 - python for DE

    import pandas as pd
    df = pd.read_csv("abc.csv")
    df.show()    

    df["marks"].min()
    df["salary"].max()
        .mean()
        .std()    more std value meaning data is skewed

Module 2 - PySpark fundamentals
    This is most imp.

    1 PB

    Spark architecture
    Reading data
    Transformations
    Filtering data
        per city what is the sales, show only cities above 10000$ sales

    Joins
    Aggregations

Module 3 - Advanced PySpark
    Window functions
    handling missing data
    complext Transformations
    writing optimized dataset

Module 4 - databricks platform
    DB workspace
    Notebooks
    Cluster management
    Running sheduled jobs

Module 5 - Delta Lake

Project:
    API Data -> ADF > Data Lake > Databricks Transformations > Delata Tables  > PBI Dashboard


> python --version

> python -m pip install pyspark pandas

> demo folder
    mypipeline.py

    sales.csv
    id,product,region,sales
    1,Laptop,North,1000
    2,Mobile,South,500
    3,Laptop,North,1200
    4,Tablet,West,700

Tools we will learn
    Python
    pyspark
    Databricks
    Delta Lake
    ADF
    Git
    PowerBI
    
        
