Scalable Architecture Design

Data Lake vs Lakehouse | Lambda vs Kappa

Learning Goal
    Understand modern data architecture
    Data Lake and Lakehouse
    Compare Lambda and Kappa architecture
    Design Scalable DE systems


So far we have learned:
    SQL
    PySpark
    Kafka
    Snowflake
    Data Warehousing
    Optimization

Company, millions of records every hour
    orders
    payments
    videos
    logs
    gps locations
    customer clicks

    Can a simple databse handle all of this ? No
    We need scalable architecture

Part 1 - Data Lake
    Data Lake is a storage system where we store data in its original/ raw format

    Real Lake - all small streams flow into one lake
    Similarly:
        CSV Files
        JSON Files
        Images
        Videos
        Logs
        XML Files
        Parquet Files

        All can be stored together
    
    Traditional Database
        Like cupboard
        Everything must be arranged properly

    Data Lake
        Like a warehouse
        Store everything first
        Organize later

    Architecture
        Applications
            Kafka
                Data Lake
                    Analytics

    Types of Data Stored    
        Structured
            Cusomter Table
            Sales Table
        
        Semi-Structured
            JSON,
            XML
        
        Unstructured
            Images

    
    Advantages
        Cheap Storage
        Massive scalability
        Store any format
        Suitable for AI/ML

    Problems    
        Data quality isues
        Duplicate data
        Data swamp risk
        No strong Governance

    What is Data Lake ?
        Centralized repository that stores structured, semi-structured, and Unstructured
        data in raw format

Part 2 - Data lakehouse
    Why data lake was not enough ?

    Poor Governance
    Poor Performance
    No ACID transcations

    Solution? 

Data Lakehouse
    What is Lakehouse ?
        Combination of: Data Lake + Data Warehouse
        Data lake Gives
            Cheap Storage
            Scalability

        Data Warehouse Gives
            ACID transactions
            Performance
            Governance
        
        Lakhouse Gives
            Both Together

    Architecture
        Kafka
            Lakehouse
                BI Tools

    Popular Technologies
        Delta Lake
        Apache Iceberg
        Apache Hudi

    Feature         Data Lake  Lakehouse        
    Raw Storage     Y           Y
    ACID Support    NO          Yes
    Governance      Limited     Strong
    Analytics       Limited     Advanced
    Performance     Moderate    High

    Which architecture is preferred today ?
    Lakhouse


PART 3 - LAMBDA ARCHITECTURE
    Problem Statement
        Company wants:
            Historical Reports
                +
            Real-Time Reports

    Example:
        Swiggy wants:
            Today's Orders
                +
            Last Year's Analysis

    Solution
        Lambda Architecture

        Lambda Has Three Layers
            1. Batch Layer
                Stores historical data.
                Example:
                    5 Years Order History

            2. Speed Layer
                Processes real-time data.
                Example:
                    Current Orders
                    Current Driver Locations

            3. Serving Layer
                Combines both results.
                Provides final output.

            Diagram
                Kafka
                    ↓
                ┌──────────┐
                │ Batch    │
                └──────────┘
                ┌──────────┐
                │ Speed    │
                └──────────┘
                    ↓
                Serving Layer
                    ↓
                Dashboard

            Advantages
                Real-time analytics
                Historical analytics
                Fault tolerance

            Disadvantages
                Complex architecture
                Duplicate logic
                Higher maintenance

    Interview Question
        Why is Lambda complex?
        Because both batch and streaming logic must be maintained.


PART 4: KAPPA ARCHITECTURE
    What is Kappa?
        Kappa removes the batch layer.
        Everything is handled using streaming.

    Diagram
        Kafka
            ↓
        Spark Streaming
            ↓
        Storage
            ↓
        Dashboard

    Example
        Every event is stored in Kafka.

    If we need historical processing:
        Replay Kafka events.

    Advantages
        Simpler
        Easier maintenance
        Less code

    Disadvantages
        Requires reliable streaming platform
        Historical replay may be expensive

    Comparison
        Feature	    Lambda	    Kappa
        Batch Layer	Yes	        No
        Streaming	Yes	        Yes
        Complexity	High	    Low
        Maintenance	Difficult	Easy
    
    Interview Question
        Which architecture is simpler?
        Kappa


Hands-On Activity
    Scenario 1
        You need to store:
            CSV
            JSON
            Images
            Videos

        Choose:
            Answer
            Data Lake

    Scenario 2
        Need:
            Analytics
            ACID Transactions
            Governance

        Choose:
            Lakehouse

    Scenario 3
        Need:
        Historical + Real-Time Analytics

        Choose:
            Lambda Architecture

    Scenario 4
        Need:
            Streaming Only
            Simple Maintenance

        Choose:
            Kappa Architecture

Interview Questions
    Q1. What is a Data Lake?
    Stores all types of data in raw format.

    Q2. Data Lake vs Lakehouse?
    Lakehouse adds ACID transactions, governance, and better performance.

    Q3. Lambda vs Kappa?
    Lambda = Batch + Streaming
    Kappa = Streaming Only