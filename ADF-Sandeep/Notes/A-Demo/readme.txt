Part 1 - Learning Objectives
    What is Data Engineering
    Why Azure Data Engineer is in huge demand
    What is ADF
    Hands-on PySpark
        VS Code
        Virtual Environment
        First PySpakr program

    Career paths and Job roles after course

Part 2 - What is Data Engineering ?
    Data Engineering builds pipelines to move raw data into clean, usable data for analytics and 
    decision-making.

    data - raw facts - batch load or real time, structured vs unstructured
    information - processed data [ what is average delivery time ? ]
    intelligence - what action you want to take after analyzing information. prediction.
                   predict sales, predict how many users will be logging new years.

Part 3 - Why Azure Data Engineer ?
    top 3 cloud platforms
    Azure Data Factory
    Azure Data Lake
    PySpark + SQL
    Big Data pipelines

Part 4 - What is Azure Data Factory ?
    Azure Data Factory is a cloud-based ETL / ELT tool

    E - Extract
        - Data from SQL, Excel, APIs [JSON/XML], Blob, AWS
    
    T - Transform
        Clean, filter, join using Data Flows/ Spark
    
    L - Load
        Store into Data Lake

        Azure Data Factory is like a data courier service
        it picks data from one place, processes it, and delivers it safely to another place
        automatically and at scale.

Part 5 - Corporate Syllabus
    Key Modules
        Azure Fundamentals 
        ADF (Pipelines, Activities, Triggers)
        Linked Services and Datasets
        Data Flows (No-code Spark)
        Azure Data Lake
        PySpark for Big Data Processing
        Azure Synapse analytics
        Real time projects


    MySQL stores data - MBs or few GBs
        CRUD apps
        Struggles - Huge dataset 100M+ rows, long running queries, parallel processing
            it runs on one machine, one CPU at a time.

    PySpark processes big data
        Data is very large (GBs TBs)
        Computation is expensive
        Parallel distributed processing
        PySpark runs across many machines cluster

    Daily scale:
        20 million users
        500 million orders
        2 billion click events
        few million payments

Part 6 - PySpark - Hands On Demo
    Step 1 - Create Project Folder
    Step 2 - Create Virtual Environment
        PS C:\vat\StudentsWorkspace\courses\ADF\Notes\A-Demo\code> python -m venv venv

    Step 3 - Activate Virtual Environment
        virtual Environment keeps project libraries isolateed - Corporate standard practice
        PS C:\vat\StudentsWorkspace\courses\ADF\Notes\A-Demo\code> .\venv\Scripts\activate

    Step 4 - Install PySpark - libraries
        (venv) PS C:\vat\StudentsWorkspace\courses\ADF\Notes\A-Demo\code> python -m pip install pyspark
            PySpark allows python to work with Apache Spark, the heart of Big Data processing
    
    Step 5 - Create First PySpark Program
            my_spark.py

Part 7 - Real Projects
    ADF triggers the pipeline
    Data is moved to Data Lake
    PySpark processes data
    Clean data goes to Synapse/ SQL

Part 8 - Career Perspective and Job Roles
    Azure Data Engineer
    Data Engineer
    Big Data Engineer
    ETL Developer
    PySpark Developer
    Cloud Data Engineer

    ADE are less in numbers, but high in demand
    
        