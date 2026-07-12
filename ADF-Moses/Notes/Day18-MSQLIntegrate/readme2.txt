ADF  + Azure SQL Database + Databricks Project

The company stores sales transactions in a Database and wants an automated solution.

Every day, new sales records are added to the database

Business Requirements
    The company wants:
        1. Read sales data from Azure SQL Database
        2. copy data to Azure Data Lake
        3. Process data using Databricks
        4. Calculate Revenue:
            Revenue = Quantity * Price

        5. Create city-wise Revenue report
        6. Store processed output
        7. Run automatically every day.


Final Architecture:
    Azure SQL Database

    Azure Data Factory

    Azure Data Lake

    Azure Databricks

    Azure Data Lake (Processed)


Part 1 - Create RG
    Search RG -> Create
    rg-sales-project
    region
    review+create

Part 2 - Create Azure SQL Database
    Search: SQL Databases -> Create
        RG - rg-sales-project
        DBName- SalesDB
        Click: Create New

        Fill:
            Server Name - salesserver12345
            region - same as RG
            adminlogin - sqladmin
            password - ? pass@12345
            Ok

    Click:  Review + Create
            Create Database


Part 3 - Allow access to Database
    Open SQL Server Resource
    Open: Networking
    Enable: Allow Azure Services
    Add your client IP
    Save

Part 4 - Create Sales Table
    Open: SalesDB
    Open: Query Editor
    login: sqladmin

    Create Table:
            CREATE TABLE Sales
            (
                OrderID INT,
                CustomerName VARCHAR(100),
                Product VARCHAR(100),
                Quantity INT,
                Price DECIMAL(10,2),
                City VARCHAR(100)
            );

    Insert Sample Data
        INSERT INTO Sales VALUES
        (1,'Amit','Laptop',1,50000,'Pune'),
        (2,'Rahul','Mouse',2,500,'Mumbai'),
        (3,'Sneha','Laptop',1,50000,'Pune');

    Verify Data
        SELECT * FROM Sales;

Part 5 - Create Data Lake
    Storage Accounts
    Click: Create

    Fill:
        Name - salesstorage12345
        RG - rg-sales-project

    AdvancedTab:
        Enable: Hierarchical Namespace
        Create Storage

    Open Storage Account:
        Create Containers
        Container 1:
            raw
        Container 2:
            processed

Part 6 - Create Data Factory
    Search: Data Factory
    Click: Create
    Fill:
        Name - adf-sales-project
        RG - rg-sales-project
        Create

    Open Data Factory
    Click:
        Launch Studio

Part 7 - Connect SQL Database
    Go: Manage
            Linked Services
            New
            Select: Azure SQL Database

        Fill:
        Name    -   LS_AzureSQL
        Server  -   salesserver12345.database.windows.net
        Database - SalesDB
        Username - sqladmin
        password - ?

        Test Connection
        Click: Create

Part 8 - Connect Data Lake
    Create Linked Service
        Select: Azure Data Lake Storage Gen2
        Fill:
            Name: LS_ADLS
            Select Storage Account
            Test
            Create

Part 9 - Create Datasets
    Create Dataset
    Select: Azure SQL Database
    Name: DS_SQL_Sales
    Table: Sales

    Create Dataset
        Select: Delimited Text
        Name: DS_RawSales
        Container: raw
        File: sales.csv

Part 10 - Copy Data from SQL to Data Lake
    Create pipeline
        Name: Copy_SQL_To_ADLS
        Drag: copy activity
        Source Tab: Select: DS_SQL_Sales
        Sink Tab: Select: DS_RawSales

    Debug
    Verify: 
        raw/sales.csv
        exists in storage

Part 11 - Create DataBricks
    Search: Azure Databricks
    Click:Create
    Fill:
        Workspace: SalesWorkspace
        RG - rg-sales-project
        Create
        Launch Workspace

Part 12 - Create Cluster
    Go: Compute
    Create Cluster
    Name: sales-cluster
    wait until: running

Part 13 - Create Notebook        
    Workspace -> Create -> Notebook

    Fill:
        Name - SalesTransformation
        Language - Python

Part 14 - PySpark Code
    from pyspark.sql.functions import col,sum

    df=spark.read.option("header","true").csv("/mnt/raw/sales.csv")

    df=df.withColumn(
        "Revenue",
        col("Quantity").cast("int")*
        col("Price").cast("double")
    )

    result=df.groupBy("City").agg(
        sum("Revenue").alias("TotalRevenue")
    )

    
    display(result)

    Run


Part 15 - Save Processed Data
    Add this
    

    result.write.mode("overwrite")\
        .csv("/mnt/processed/city_revenue")

    Run Notebook Again


Part 16 - Connect Databricks to ADF
    ADF: Manage -> LinkedServices -> New -> Azure Databricks

    Select: Workspace
    Cluster
    Create

Part 17 - Execute notebook from ADF
    Create pipeline:
        Sales_ETL_Pipeline

    Add: Databricks Notebook Activity
    Select: SalesTransformation
    Connect Activities: Copy Activity -> Databricks Notebook
    Save
    Publish
    Debug


Final Result
    Azure SQL Database
    ADF Copy Acitivty
    ADLS raw/sales.csv
    ADF triggers Databrics Notebook
    Revenue Calculation
    ADLS processed/city-revenue

