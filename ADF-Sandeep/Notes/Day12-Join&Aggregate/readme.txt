Final Goal
    File 1 - Customers
        customer_id,name,city
        1,Amit,Pune
        2,Rahul,Mumbai
        3,Sneha,Delhi

    File 2 - Orders
        order_id,customer_id,amount
        101,1,500
        102,2,300
        103,1,200        

Requirement:
    Join both files
    Calculate total order amount per customer

Final Output:
    customer_id,name,city,total_amount
    1,Amit,Pune,700
    2,Rahul,Mumbai,300    

Customers + Orders → JOIN → GROUP → SUM(amount)


FINAL GOAL
    Read 2 CSV files from Azure Storage
    Join them
    Calculate total amount
    Save output file in output folder




FINAL FLOW
    Create Storage → Upload Files → Create ADF → Create Pipeline → Data Flow → Join → Aggregate → Output

PART 1 — Create Storage (VERY FIRST STEP)
    STEP 1 — Open Azure Portal
        Go to: https://portal.azure.com
        Login

    STEP 2 — Create Storage Account
        Search → Storage accounts
        Click → Create
        Fill:
            Resource Group → Create new (example: rg-adf-demo)
            Storage name → adfdemostorage123 (unique)
            Region → nearest
            Performance → Standard

        Click Review + Create → Create
        Wait for deployment

PART 2 — Create Containers
    STEP 3 — Open Storage Account
        Go to created storage

    STEP 4 — Create Containers
        Click Containers

        Create 2 containers:
            inputfiles
            outputfiles

        Storage ready

PART 3 — Upload Files
    STEP 5 — Prepare Files (on your system)
        customers.csv
            customer_id,name,city
            1,Amit,Pune
            2,Rahul,Mumbai
            3,Sneha,Delhi
        orders.csv
            order_id,customer_id,amount
            101,1,500
            102,2,300
            103,1,200

    STEP 6 — Upload
        Go to container:
            inputfiles
            Upload both files

PART 4 — Create Azure Data Factory
    STEP 7 — Create ADF
        Search → Data Factory
        Click → Create

        Fill:
            Resource Group → same as storage
            Name → adf-demo-project
            Region → same

        Click Create

PART 5 — Open ADF Studio
    STEP 8 — Launch Studio
        Open Data Factory
        Click Launch Studio

PART 6 — Create Linked Service (IMPORTANT)
    STEP 9 — Go to Manage
        Left side → ⚙️ Manage

    STEP 10 — Create Linked Service
        Click → Linked Services → + New

        Select:
            Azure Blob Storage

        Fill:
            Name → LS_Blob
            Authentication → Account key
            Storage → select your storage

            Click Test Connection → OK

        Connection created

PART 7 — Create Pipeline
    STEP 11 — Go to Author
        Click Author
        
    STEP 12 — Create Pipeline
        + → Pipeline

        Rename:
            Join_Aggregate_Pipeline

PART 8 — Add Data Flow
    STEP 13 — Add Data Flow Activity
        Drag Data Flow

        Rename:
            Join_Transform

PART 9 — Create Data Flow
    STEP 14
        Click activity → Settings → + New
        New tab opens → click it
        Now you are inside Data Flow canvas

PART 10 — Add Source 1 (Customers)
    STEP 15
        Click Add Source
        Create dataset:
            Azure Blob → CSV
            Name → DS_Customers
            Linked Service → LS_Blob
            Container → inputfiles
            File → customers.csv

        Click OK

        Click Data Preview → Start Debug → Refresh

PART 11 — Add Source 2 (Orders)
    STEP 16
        Click + → Add Source

        Create dataset:
            Name → DS_Orders
            File → orders.csv

        Preview data

PART 12 — JOIN
    STEP 17
        Click + after Customers
        Select → Join

        Configure:
            Left → Customers
            Right → Orders
            Condition:
            customer_id == customer_id

            Join type → Inner

PART 13 — AGGREGATE
    STEP 18
        Click + → Aggregate

        Group By:
            customer_id
            name
            city
            Add column:
            total_amount

        Expression:
            sum(toInteger(amount))

PART 14 — SINK (OUTPUT)
    STEP 19
        Click + → Sink

        Create dataset:
            Name → DS_Output
            Linked Service → LS_Blob
            Container → outputfiles
            
PART 15 — FIX FILE OUTPUT
    STEP 20
        Sink → Optimize tab
        ✔ Select → Single partition

    STEP 21
        Sink → Settings tab
        ✔ Output to single file
        ✔ File name:
            join_output.csv

PART 16 — RUN PIPELINE
    STEP 22
        Go back to pipeline
        Click:
            ✔ Save All
            ✔ Publish All

        Start Debug Session
        Click Debug

PART 17 — CHECK OUTPUT
    STEP 23
        Go to Storage → outputfiles

        Open:
            join_output.csv

FINAL OUTPUT
    customer_id,name,city,total_amount
    1,Amit,Pune,700
    2,Rahul,Mumbai,300

FINAL UNDERSTANDING
    2 Files → Join → Group → Sum → Output

YOU COMPLETED (INDUSTRY LEVEL)
    ✔ Storage setup
    ✔ Linked Service
    ✔ Data Flow
    ✔ Join
    ✔ Aggregate
    ✔ Output control