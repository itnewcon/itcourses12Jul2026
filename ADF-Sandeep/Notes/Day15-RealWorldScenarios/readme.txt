Real-World Scenarios
    What you will learn

    Incremental Load
    API integration
    Metadata-driven pipelines

Don't process everything -> Process only NEW data -> Automate smart pipelines

Part 1 - Incremental Load
    Every day new data comes
    You should not process old data again.

    Process full file daily (slow + costly)

    Process only new records

sales.csv
    id,name,amount,date
    1,Amit,500,2024-01-01
    2,Rahul,300,2024-01-02
    3,Sneha,700,2024-01-03    

Tomorrow new row:
    4,Neha,200,2024-01-04

we should process only:
    date > last_run_date

Step by Step

Step 1 - Create Pipeline
    Name: Incremental_Load_Pipeline

Step 2 - Create Parameter
    Add Parameter:
        Name -> lastRunDate
        Type -> String

Step 3 - Data Flow
    Add Data Flow

    Add Source -> sales.csv

    Add Filter
        date > toDate($lastRunDate)

    Only new data selected

Step 4 - Store New Data
    Sink -> outputfiles

Important
    lastRunDate comes from:
        Database
        Variable
        Previous run
    

























