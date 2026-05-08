AWS Big Data Services
    We worked with EC2 and S3 - compute and storage
    Today we move to Big Data Services in AWS
    Where we handle:
        Huge datasets (GBs, TBs, PBs)
        Analytics and insights
        Fast Processing

What is Big Data Processing
    Storing and Analyzing massive data using distributed systems
    Traditional systems fail when:
        Data is too large
        Processing is too slow

        So we use distributed frameworks like Haddop and Spark.

Service 1: Amazon EMR
    Amazon EMR stands for: Elastic MapReduce

        It is a managed service to run:
            Hadoop
            Spark
            Hive

            Without installing manually


    Idea: Instead of setting up a cluster manually: AWS creates a cluster for you automatically.


    What EMR Does
        Processes large datasets
        Runs distributed jobs
        Uses multiple machines

    Example:
        You have 1 TB of log data

        Using EMR:
            Data is split
            Processed across many machines
            Results combined

        
Service 2: Amazon Redshift
    A data warehouse service
    Used for:
        Analytics
        SQL queries
        Business intelligence

    Difference from EMR


    Feature     EMR                     Redshift
    Type        Processing              Storage + Analytics
    Used        Big Data Processing     Data Warehouse
    Query       Spark/Hadoop            SQL

    Company wants:
        Monthly sales report:
            Data stored in Redshift
            Query using SQL
            Get results fast

        EMR is used for ? -> Processing
        Redshift is used for ? -> Analytics

EMR Architecture + Use Cases
    EMR cluster consists of multiple nodes

    1. Master Node
        Controls everything
        Assigns tasks

    2. Core Nodes
        Store data (HDFS)
        Process data

    3. Task Nodes
        Only process data
        No storage

    Master Node  

    Core Nodes (Storage + Processing)

    Task Nodes (Processing only)      

    Think of it like:
        Manager -> Master Node
        Workers -> Core Nodes
        Temporary Workes -> Task Nodes

Use Case of EMR
    1. Log Processing
        Analyze website logs

    2. Data Transformation
        Convert raw data -> Structured data

    3. Machine Learning
        Train ML models on large datasets

    4. ETL pipelines
        Extract -> Tranform -> Load data


Hands on: Launch EMR Cluster
    Create a real EMR cluster

    EMR is NOT free tier -> Use small cluster and terminate after demo

    1. Go to AWS Console

    2. Create cluster

    3. Choose Configuration
        Cluster name: demo-emr-cluster
        Application:
            Spark
            Hadoop

    4. Hardware
        Instance type: m5.xlarge (or smallest available)
        Nodes: 1-2 (for demo)

    5. Security
        Use existing key pair

    6. Click: Create Cluster
        Wait:
            Cluster will take 5-10 minutes

What to Check ?
    Cluster Status
        Starting → Running    

    Cluster Status
        Starting → Running

    Applications
        Spark available        


Behind the scenes:
        AWS created multiple servers
        Installed Hadoop/Spark
        Connected them into a cluster        



Terminate Cluster
    After demo:
        Select cluster
        Click Terminate

Always terminate EMR cluster to avoid billing.

Today we learned:
    EMR → Big data processing
    Redshift → Data warehouse
    EMR architecture
    Real cluster demo

Amazon EMR is a managed big data platform used to process large datasets using frameworks like Spark and Hadoop