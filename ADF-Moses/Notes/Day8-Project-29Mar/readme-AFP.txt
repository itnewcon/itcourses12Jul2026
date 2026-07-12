Company received CSV files daily.
Whenver a file is uploaded -> automatically process it and store data.

Flow:
    Blob storage (file upload) ↓
    Trigger (event-based) ↓
    Pipeline  ↓
    Copy data → SQL Database



Part 1 - Create Storage (Upload File)
    Step 1 - Create Storage Account
        Visit portal
        Click - Create Resource
        Search - Storage Account
        Click - Create

        Fill:
            Resource Group - Same as ADF
            Name - storagetest123 (unique)
            Region - same
            Click - Create

    Step 2 - Create Container
        Open Storage Account
        Click Containers
        Click + Container

        Fill:
            Name -> inputfiles
            Access -> Private
            Click Create

    Step 3 - Upload File
        Create a file on your computer - sales.csv
        id,name,price
        1,Laptop,800
        2,Phone,500

        Now upload:
            1. Open container inputfiles
            2. Click Upload
            3. Select sales.csv
            4. Upload

Part 2 - Create SQL Database        
    Step 4 - Create Azure SQL
        Click Create Resource
        Search SQL Database
        Click Create

        Fill:
            DB Name -> SalesDB
            Server -> Create New
            Username/password -> Note it
            Click Create

    
    Step 5 - Create Table
        Open DB -> Query Editor

        Run:
            CREATE TABLE Sales (
                id INT,
                name VARCHAR(50),
                price INT
            );


Part 3 - Create ADF Pipeline
    STEP 6 — Open ADF Studio
        Author tab → + → Pipeline

        Rename:
            Copy_File_Pipeline

    STEP 7 — Create Linked Services
        Go to: Manage → Linked Services → + New

        Create 2:
            Azure Blob Storage
            Azure SQL Database

            Test connection → OK

    STEP 8 — Create Datasets
        Dataset 1 (Source)
            Type → Blob Storage
            File → sales.csv

        Dataset 2 (Sink)
            Type → SQL Database
            Table → Sales

    STEP 9 — Add Copy Activity
        Drag - Copy Data activity
        Rename → Copy_Sales_Data

        Configure:
            Source: Dataset → Blob dataset
            Sink: Dataset → SQL dataset

    STEP 10 — Debug
        Click - Debug

    STEP 11 — Verify
        Go to SQL:
            SELECT * FROM Sales;
            Data should appear

    Pipeline working            



PART 4 — Event-Based Trigger
    STEP 12 — Add Trigger
        Top → Add Trigger → New/Edit

        Click:  + New

    STEP 13 — Configure Event Trigger
        Fill:   Name → File_Upload_Trigger
                Type → Event
        Storage settings:
            Storage account → your storage
            Container → inputfiles
        Event:
            Blob created (file upload)

        Meaning:
            “When file uploaded → pipeline runs automatically”

    STEP 14 — Attach Pipeline
        Select:
            your pipeline (Copy_File_Pipeline)

    STEP 15 — Publish
        Click: Publish All

    STEP 16 — Start Trigger
        Go to: Manage → Triggers

        Start: File_Upload_Trigger


FINAL TEST
        STEP 17 — Upload New File
                Upload another file: sales2.csv

        RESULT
            Automatically:
                Trigger fires
                Pipeline runs
                Data copied to SQL

WHAT YOU BUILT
    Real data pipeline
    Automated trigger
    File-based processing
    Cloud ETL system                

REAL COMPANY USE
    Banking → transaction files
    E-commerce → order data
    Logs → system monitoring    

FINAL LEARNING
    Concept	        You Did
    Pipeline	    Created
    Copy Activity	Implemented
    Trigger	        Automated
    Event Trigger	File-based automation    



Issue is with the data mapping as file I have uploaded is 
taking all the datatypes as String however in SQL database 
the column ID and Price is Int and product is varchar