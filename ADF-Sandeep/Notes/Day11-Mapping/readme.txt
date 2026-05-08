
Perfect  — now I’ll guide you from absolute ZERO to complete output, using your file `sales_map.csv`.
✔ Follow this exactly — no assumptions, beginner friendly.

FINAL GOAL
    ✔ Read `sales_map.csv`
    ✔ Filter data (price > 400)
    ✔ Add new column (tax)
    ✔ Save output file


# STEP 1 — Open Azure Data Factory

    1. Go to ✔ [https://portal.azure.com](https://portal.azure.com)
    2. Open your Data Factory
    3. Click ✔ Launch Studio



# STEP 2 — Create Pipeline

    1. Click Author (left side)
    2. Click + → Pipeline

    Rename:

    ✔ `Day9_DataFlow_Pipeline`



# STEP 3 — Add Data Flow Activity

    1. Left side → search:

        ✔ Data Flow

    2. Drag it to canvas

        Rename:

        ✔ `Transform_Sales_Data`



# STEP 4 — Create Data Flow
    1. Click Data Flow activity
    2. Go to Settings tab
    3. Click:
        ✔ + New
        ✔ New tab will open at top:
        ✔ `DataFlow1`

    ## IMPORTANT
        ✔ Click that tab:
        ✔ DataFlow1

    Now you are inside Data Flow canvas


# STEP 5 — Add Source
    1. Click:
        ✔ Add Source



# STEP 6 — Create Dataset
    On right side:
        ✔ Dataset → click New

    ## Select:
        * Azure Blob Storage
        * Delimited Text (CSV)

        ✔ Click Continue


    ## Fill details:
        * Name → `DF_Input_Sales`
        * Linked Service → your storage
        * File path type → File path in container
        * Container → `inputfiles`
        * File → select:

        ✔ `sales_map.csv`
        ✔ Click OK



# STEP 7 — Preview Data
    1. Click Data Preview
    2. Click ✔ Start Debug Session
    ⏳ Wait 2–5 minutes
    3. Click ✔ Refresh
    Now you will see data

# STEP 8 — Add Filter
    1. On Source → click +
    2. Select ✔ Filter

    ## Expression:
    text
    toInteger(price) > 400

    🎤 Meaning:
        ✔ Only rows with price > 400



# STEP 9 — Add Derived Column
    1. On Filter → click +
    2. Select ✔ Derived Column

    ## Add Column:
        * Name → `tax`

    ## Expression:
        text
        toInteger(price) * 0.1

    Meaning:
        ✔ 10% tax



# STEP 10 — (IMPORTANT) Clean Columns
    ✔ Your file has many columns
    ✔ We only need some

    ## Add Select Transformation
        1. Click + after Derived Column
        2. Select ✔ Select

    ## Choose columns:
        ✔ id
        ✔ name
        ✔ price
        ✔ tax

    Remove others



# STEP 11 — Add Sink (Output)

    1. Click + after Select
    2. Select ✔ Sink

    ## Create dataset:

    Click New

    Select:
        * Azure Blob Storage
        * Delimited Text

    Fill:
        * Name → `DF_Output_Sales`
        * Linked Service → your storage
        * Container → `outputfiles`

    ✔ Click OK


# STEP 12 — Fix File Name (IMPORTANT)

    Go to Sink → Settings tab

    ## Change:
    ✔ File name option → Output to single file

    ## Set file name:
    text
    output.csv


# STEP 13 — Mapping

    Go to Mapping tab

    ✔ Click Auto Mapping

# STEP 14 — Run Pipeline
    1. Go back to pipeline tab
    2. Click ✔ Debug

    ⏳ Wait for completion


# STEP 15 — Check Output

    1. Go to Azure Portal
    2. Open Storage
    3. Go to:

    ✔ `outputfiles`

    ✔ Open:

    ✔ `output.csv`


# FINAL OUTPUT
    csv
    id,name,price,tax
    1,Laptop,800,80
    2,Phone,500,50


# FINAL FLOW
    text
    Source → Filter → Derived Column → Select → Sink

# COMMON ERRORS (VERY IMPORTANT)

    Spark cluster error
    ✔ Start Debug Session


    price is string
    ✔ Use:

    text
    toInteger(price)


    file name is part-0000

    ✔ Use:

    ✔ Output to single file

# YOU COMPLETED

    ✔ Full Data Flow pipeline
    ✔ Transformation logic
    ✔ Output control
    ✔ Real ETL process

# NEXT STEP
    Now you are ready for:
        ✔ Join 2 files (very important)
        ✔ Aggregate (sum, count)
        ✔ Remove duplicates
        ✔ Real industry project


        ✔ Tell me: “Next: Join example” 


*** File name option 'Output to single file' requires 'Single partition' to be the selected partition type.
    Upload output.csv to outputfiles

    STEP 1 — Go to Sink

    ✔ Open your Data Flow
    ✔ Click Sink (last box)

    STEP 2 — Open Optimize Tab

    ✔ On right side, click:

    ✔ Optimize tab

    STEP 3 — Change Partitioning

    You will see:

    ✔ Partitioning → currently set to Use current partitioning

    Change it to:

    ✔ Single partition

    This is the MOST IMPORTANT step

    STEP 4 — Go Back to Settings

    ✔ Click Settings tab

    Now:

    ✔ Select Output to single file
    ✔ File name:

    output.csv
    STEP 5 — RUN AGAIN

    ✔ Go to pipeline
    ✔ Click Debug

    FINAL RESULT

    ✔ Now you will get:

    ✔ File name: output.csv
    ✔ Single file (no part-0000)

    WHY THIS HAPPENS (INTERVIEW LEVEL)
    Concept	Explanation
    Partitioning	Spark splits data into parts
    Multiple partitions	Multiple output files
    Single partition	One output file

    ✔ Data Flow = Spark → parallel processing
    ✔ So multiple files are default

    FINAL UNDERSTANDING
    Multiple partitions → part-0000 files
    Single partition → one output.csv