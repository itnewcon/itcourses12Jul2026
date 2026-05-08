Part 1 - Introduction and Setup

    We are going to learn how to build real-time data pipelines in the cloud using ADF
        Build ETL pipelines
        Move data between system between systems
        Automate workflows

    What is Azure Data Factory?
        ADF, cloud-based data integration service provided by
            MS inside
            MS Azure

        ADF is used to:
            Extract data
            Transform Data
            Load data
            Automate workflows

        It is mainly used for ETL and ELT processes

    What is ETL ?
        E-Extract
        T-Transform
        L-Load

        Extract -> Sales data from CSV
        Transform -> Clean and Format
        Load  -> Store into SQL database

        ADF automates this process.

    Example:
        You have:
            Customer data in SQL
            Sales data in Excel
            Logs in Blob storage
            API data from website
        You want:
            Combine everything
            Clean it
            Load into Data Warehouse
            Create PowerBI report

        Instead of manual work ADf does it automatically.

Part 2 - Why Azure Data Factory?
    Why companies use ADF
        Fully managed cloud service
        No infrastructure maintenance
        Scalable
        Secure
        Integrates with multiple services
    
    It integrates with:
        Azure SQL
        Blob Storage
        Data Lake
        Synapse
        Databricks
        REST APIs

    ADF is basically the "Manager" of all data movement in Azure

Part 3 - Azure Ecosystem 
    how ADF fits in the ecosystem of Microsoft Azure
    Azure has many services:
        Storage Services (Blob, Data Lake)
        Database Services (Azure SQL)
        Analytics Services (Synapse)
        Compute Services (VMs, Functions)
        Reporting (PowerBI)

    Azure Data Factory acts as:
        the orchestrator
        automation engine
        workflow manager

    Think of ADF as the "Brain" coordinationg data flow

Part 4 - Create Azure Account
    Always delete unused resources.

Part 5 - Azure Portal     
    After login:

    Go to:
        https://portal.azure.com

    This is called Azure Portal.

    The main dashboard of Microsoft Azure.

        Search Bar (Top center)
        All Services
        Resource Groups
        Create Resource
        Subscriptions
        Cost Management 

Part 6 - Create Resource Group
    Search → Resource Groups
    Click → Create
    Select Subscription
    Resource Group Name → RG-ADF-Training
    Region → Central India
    Click Review + Create
    Click Create

    Done

    Note: Region selection is important for latency & cost.

Part 7 - Core concepts of Azure Data Factory
    There are 3 main core components
        1. Pipeline
        2. Linked Service
        3. Dataset

        These 3 form the foundation of everything in ADF
    
    1. Pipeline
        Pipeline simply means workflow
            A pipeline is a collection of activities that are executed together to complete task
            
            We want to Copy data -> Transform it -> Load into a database

            That entire process is one pipeline

            copy -> Transform -> Load

        What Does a Pipeline Contain ?
            Activities
            Control Logic
            Execution flow

            Pipeline = Project
            Activity = Task inside the project

            Project: Build a house
                tasks
                    lay foundation
                    build walls
                    install roof
                
                Similarly in ADF:
                    Pipeline: Load Sales Data
                        Copy file
                        Clean data
                        Insert into SQL

    2. Linked Service
        We move to the second component

        Linked Service is the connection layer
        it tells ADF how to connect to an external system
        without a linked service, ADF cannot access any data

        ADF can connect to 
            Azure SQL Database
            Azure Blob Storage
            On-prem SQL Server
            REST APIs
            FPT servers
        
        What does a linked service contain ?
            it contains connection information as:
                server name
                database name
                authentication method
                username/password or managed identity

            Think of linked service as 
                WiFi connection details
                before browsing a website, you must connet to wifi

                Similarly, before accessing data, ADF must connect through Linked Service
            
            No Linked Service = No data connection

    3. Dataset
        Now the third component, dataset represents the structure of the data you want to use.
        It does not store data.
        It only defines metadata about the data

        What does dataset define ?
            File path
            Table name
            File format (CSV, JSON)
            Schema (columns and data types)

        
        storage account -> many files

        Linked Service connects to: Blob storage
        Dataset specifies: sales.csv

    Linked Service = Connection to library
    Dataset = Specific Book inside library

    Pipeline = Person reading and processing the book

    What is the difference between Linked Service and Dataset ?
    LS -> Defines connection to data source
    Dataset -> Defines specific data structure 

    If blob storage is the data source, linked service connects to the storage account
    dataset points to a specific file inside that storage account.


ADF works 
    Linked Service ( connect to system )
    Dataset ( Identify data structure )
    Pipeline ( Process the data using activities )

    Linked Service connects to Blob Storage
    Dataset points to sales.csv
    Pipeline copies data to SQL

    Pipeline = What to do
    Linked Service = Where to connect
    Dataset = What data to use

1. What is a Pipeline in ADF?
A) A database
B) A workflow containing activities
C) A storage account
D) A connection string

2. A Linked Service mainly defines:
A) File structure
B) Schema
C) Connection to external system
D) Execution logs

3. A Dataset represents:
A) Server configuration
B) Data structure or data reference
C) Pipeline logic
D) Monitoring details

4. Which component contains authentication details?
A) Pipeline
B) Dataset
C) Linked Service
D) Trigger

5. Which is the correct hierarchy?
A) Dataset → Pipeline → Linked Service
B) Linked Service → Dataset → Pipeline
C) Pipeline → Dataset → Linked Service
D) Pipeline → Linked Service → Dataset

Section B — Concept Understanding

6. A pipeline can contain:
A) Only one activity
B) Multiple activities
C) Only datasets
D) Only linked services

7. Without a Linked Service, ADF:
A) Can still access data
B) Cannot connect to data source
C) Automatically creates connection
D) Uses default credentials

8. A Dataset must be associated with:
A) Trigger
B) Linked Service
C) Monitor
D) Resource Group

9. Which component defines file format (CSV, JSON)?
A) Linked Service
B) Pipeline
C) Dataset
D) Trigger

10. Linked Service does NOT define:
A) Server name
B) Authentication
C) Table schema
D) Credentials