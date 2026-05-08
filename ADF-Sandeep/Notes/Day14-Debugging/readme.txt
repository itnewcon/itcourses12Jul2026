Wrangling Data Flow

What is Wrangling Data Flow ?
    Wrangling Data Flow = Excel-like (Power Query Style ) data transformation inside ADF

    Mapping Data Flow    --  Complex pipelines (Spark)
    Wrangling Data Flow  --  Quick, Visual, Excel-style cleaning

Wrangling Data Flow is like using Excel inside Azure Data Factory to clean and transform
data visually.


What we will build ?

input: sales_map.csv

Do:
    Filter data
    Remove unwanted columns
    Add new column
    Clean data

    Output: Clean CSV file

Step 1 - Open ADF
    Launch Studio

Step 2 - Go to Author

Step 3 - Create Data Flow
    + Data Flow

Step 4 - Select Type
    You will see two options:
        Mapping Data Flow
        Wrangling Data Flow
    
    Select:
        Wrangling Data Flow
        Rename: Wrangle_Sales_Data

    Now new screen opens (looks like Excel)

Step 5 - Add Source Data
    Click:
        Add Source

    Choose:
        Azure Blob Storage
        Select your storage
        Container -> Inputfiles
        File->sales_map.csv

    Ok

    Data will load like excel table

Step 6 - Data Profiling
    At top, enable:
        Column profile
        Data preview
    
    You will see:
        Min/Max
        Null values
        Data type

        This helps understand data quality

Step 7 - Filter Data
    Click Column price
        Click: Filter -> Condition
        Add: price > 400
        only high-value rows remain
    
Step 8 - Remove Unwanted Columns
    Select columns you don't need
    Right-click -> Remove

    Example:
        Remove:
            OrderID
            City

Step 9 - Add New Column
    Add Collumn -> Custom Column
    Name: tax
    price * 0.1

    New column created

Step 10 : Rename Column
    RC column -> Rename

Step 11 - Clean Data
    Remove nulls
    Replace values
    Change data type

    Convert price -> Number

Step 12 - Save and Apply
    Save

Step 13 - Add to pipeline
    Go to pipeline
    Add Data Flow activity

    Select: Wrangle_Sales_Data

Step 14 - Add Sink (Output)
    Configure Output
        Container -> outputfiles
        File -> Wrangle_output.csv

Step 15 - Run
    Save All
    publish all
    Debug

id,name,price,tax
1,Laptop,800,80
2,Phone,500,50        

Final Flow
    Source → Filter → Remove Columns → Add Column → Output

WHY USE WRANGLING?
    No coding
    Fast transformations
    Excel-like
    Easy for beginners    

    