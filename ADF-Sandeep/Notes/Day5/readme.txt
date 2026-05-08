Copy Activity and Data Movement

We learned about IR, which is the engine that actually moves and processes data inside Maz

We covered:
    Azure IR
    Self-hosted IR
    Managed VNet IR
    Hybrid connectivity scenarios

Today we are learning the most important activity in Azure Data Factory
That activity is called Copy Activity.

Today's Objectives:
    Understand Copy Activity
    Configure Source and Sink
    Understand Mapping and Schema Drift
    Understand Fault Tolerance
    Build a real pipeline: Blob Storage - Azure SQL Database

    By the end of today, you will be able to build a data ingestion pipeline.

Part 1 — What is Copy Activity?
    Copy Activity is used to move data from one data source to another

    Copy Activity = Data Transfer Tool

    It is the most commonly used activity in azure data factory

    It copes data between:  
        Databases
        Cloud storage
        APIs
        Data warehouses
        On-premise systems

    Source -> CSV file in Blob Storage
    Destination -> SQL Database table

    CA reads data from source and writes it into the destination

Basic architecture
    Pipeline -> Copy Activity -> Source -> Destination

    Blob Storage -> Azure SQL Database

Part 2 - Source and Sink Configuration
    CA has 2 main parts

    Source
        source is where data comes from 
            Blob storage
            SQL Database
            Data Lake
            REST API
            File system

        In configuration, we define:
            Dataset
            File path
            Query (for databases)

    Sink
        Sink is where data will be stored

        Azure SQL Database
        Synapse
        Data Lake
        Blob Storage

        Sink configuration includes:
            Destination dataset
            Table name
            Write behavior

        Source: Blob Storage -> Sales.csv
        Sink: SQL Database -> Sales Table

Part 3 - Mapping and Schema Drift
    When copying data, columns must match

        Example source file:

        | ID | Product | Price |

        Destination table:

        | ID | Product | Price |

        ADF uses Mapping to match columns.

    Mapping
        Mapping defines how source columns map to destination columns

        Source          Destination
        ID              ID
        Product         Product
        Price           Price

        ADF can automatically map columns
        But sometimes manual mapping is required

    Schema Drift
        Schema Drift means structure of data changes over time

        Example:
            Old file:   ID, Name, Price
        
            New file:  ID, Name, Price, Category

        if pipeline breaks due to new column -> that's schema drift

        ADF supports schema drift handling so pipelines remain flexible

    
Part 4 - Fault Tolerance
    the pipeline can handle errors without stopping completely

    Examples:
        Skip corrupted rows
        Retry failed activities
        Continue processing

    ADF provides options like:
        Retry attempts
        Timeout configuration
        Skip incompatible rows

    This is important in production pipeline


Part 5 - Hands On

Copy Blob Storage -> Azure SQL Database

Now we will build our first real ingestion pipeline

Step 1 — Prepare Data
    Upload a CSV file to Blob Storage.

    Example file:
    ID,Product,Price
    1,Laptop,800
    2,Phone,500
    3,Tablet,350

    Upload it to container datafiles.

Step 2 — Create Azure SQL Database
    Go to Azure Portal.

    Create:
        Azure SQL Database

    Provide:
        Database Name -> SalesDB
        Server name -> Create new
        Authentication -> username/password

    After creation, open Query Editor

    Create table:
        CREATE TABLE Sales (
            ID INT,
            Product VARCHAR(50),
            Price INT
        );

Step 3 - Create LS
    Inside ADF Studio:
        Goto Manage->LS->New
        Create 2 LS:
        1. Az Blob Storage
        2. Az SQL Database

        Test both connections

Step 4 - Create Datasets
    Create 2 datasets:
    Dataset 1:
        Blob Storage CSV file

    Dataset 2:
        AZ SQL table Sales

Step 5 - Create Pipeline
    Go to Author -> + Pipeline
    Name::   Copy_Sales_Data

    Drag Copy Acitivity into pipeline

Step 6 - Configure Source
    Select Copy Activity -> Source tab
    Choose: Blob Storage dataset
    Verify file path.

Step 7 - Configure Sink
    Go to Sink tab
    Select dataset
    Az SQL dataset
    Choose table: Sales

Step 8 - Mapping
    Go to Mapping tab
    ADF will automatically detect 
    ID -> ID
    Product -> Product
    Price -> Price

Step 9 - Debug Pipeline
    Click Debug
    ADF runs the pipeline
    Data will be copied from Blob -> SQL

Step 10 - Verify Data
    Open SQL query editor
    Select *
    From Sales

    ID	Product	Price
    1	Laptop	800
    2	Phone	500
    3	Tablet	350



