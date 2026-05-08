Linked Services and Dataset

What we learned:
    What Azure Data Factory is
    ETL Concepts
    Core components like pipelines, datasets and linked services

    Created our first Data Factory
    Opened ADF studio
    Created and ran our first pipeline

    We will go deeper into how Azure Data Factory connects to data sources

Today's learning objectives:
    Understand Linked Services
    Understand Datasets
    Learn Dataset types
    Understand schema and structure
    Connect to Blob Storage
    Create dataset and previous data

    You will understand how ADF connects to data systems and reads data

Part 1 - What is LS ?
    LS represents a connection to external data source or compute service
    LS = Connection

    it contains connection details
        Server name
        Authentication type
        Username/ password
        Access keys 
        Connection string

    ADF uses LS to connect to data systems.

    Examples of LS:
        ADf can connect to many data sources ?
            Azure Blob Storage
            Azure SQL Database
            Azure Data Lake
            REST APIs
            On-premise SQL Server
            FTP/SFTP servers

        Each connection is defined as a Linked Service


    Pipeline = Workflow
    Dataset = Data structure
    LS = Connection to DS

Part 2 - What is a Dataset ?
    Dataset represents the structure of the data within a linked service

    Dataset = Specific data inside a source

    Dataset defines:
        File path
        Table name
        File format
        Data structure
        Schema

    LS -> Azure Blob Storage
            [ sales.csv, customers.csv, products.csv ]

    ADF architecture:
        LS - connect to data source
        Dataset - Idnetify specific data
        Pipeline - process the data

Part 3 - Dataset Types
    ADF supports many dataset types

    File-Based Datasets
        Used for files stored in storage systems
        Example:
            CSV, Excel, XML, JSON

        Common Storage Sources:
            Blob storage
            Data Lake
            File Systems


    Table-Based Datasets
        Used for databases

        Azure SQL tables
        MySQL tables
        PostgreSQL tables
        Oracle tables

        Dataset represents a database table

    API-Based Datasets
        Used when data comes from APIs
        REST API
        Web services
        SaaS applications

        ADF can pull data from APIs using REST datasets

    

Part 4 - Schema and Structure Understanding
    A dataset also defines schema
        Structure of data

    Example CSV file:
    Int String
    ID  Name    City
    1   Sandeep Pune

    ADF reads this structure while processing data

Part 5 — Hands-On Practical
Connect Blob Storage → Create Dataset → Preview Data

(40–50 Minutes)

Now let’s do practical.

Step 1 — Create Storage Account

Go to Azure Portal.

Click Create Resource

Search:

Azure Storage Account

Fill details:

Resource Group → RG-ADF-Training

Storage Name → adfstorage123

Region → same region

Click Create.

Step 2 — Create Container

After storage is created:

Go to Containers

Click + Container

Name:

datafiles

Click Create.

Step 3 — Upload Sample File

Upload a CSV file like:

sales.csv

Example content:

ID,Product,Price
1,Laptop,700
2,Phone,400
3,Tablet,300

Upload file.

Step 4 — Create Linked Service

Now open ADF Studio.

Go to:

Manage Tab → Linked Services → New

Select:

Azure Blob Storage

Provide details:

Name → LS_BlobStorage

Authentication → Account Key

Storage account → select your storage

Click Test Connection

If successful → Click Create.

Step 5 — Create Dataset

Go to:

Author Tab → + → Dataset

Select:

Azure Blob Storage

Choose format:

Delimited Text (CSV)

Fill details:

Dataset Name → DS_SalesFile
Linked Service → LS_BlobStorage
File Path → datafiles/sales.csv

Click Create.

Step 6 — Preview Data

Inside dataset:

Click Preview Data

ADF will read the file.

You should see:

ID	Product	Price
1	Laptop	700
2	Phone	400
3	Tablet	300

Congratulations 🎉

ADF successfully connected to your data source.

🔵 Part 6 — Concept Recap (10 Minutes)

Important architecture:

ADF
→ Linked Service (Connection)
→ Dataset (Data structure)
→ Pipeline (Processing workflow)

🎯 End of Day 3 Outcome

By the end of Day 3, students can:

✔ Create Linked Service
✔ Connect to Blob Storage
✔ Create Dataset
✔ Understand schema and structure
✔ Preview data in Azure Data Factory

This is the foundation of data connectivity in ADF.