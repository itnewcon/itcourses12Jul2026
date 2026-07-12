Data Warehousing
OLAP systems
Fact and Dimension
SCD

We move to a modern cloud data warehouse: Snowflake

Why do companies move from traditional databases to cloud ?
    Scalability, Speed and Flexibility

Learning OBJECTIVEs
    Understand what a Data Warehouse is.
    Differentiate between OLTP and OLAP systems
    Explain Fact and Dimension tables
    Understand Slowly Changing Dimensions (SCD).
    Explain why organizations are moving to cloud data warehouses.
    Describe Snowflake architecture.
    Understand Virtual Warehouses.
    Explain Storage and Compute Separation
    Understand Micro-partitions
    Answer Snowflake interview questions and MCQs confidently.

One of the most important topic in DE and Anlaytics
Data Warehousing and Snowflake Architecture.

If you are planning a career as a:
    Data Engineer,
    Snowflake Developer,
    BI Developer,
    Cloud Engineer,
    Analytics Engineer,

then today's concepts are extremely important.

Why Data Warehouses exist.
Because Snowflake is actually a modern cloud data warehouse

Part 1: What is a Data Warehouse?
    First, imagine a company like Amazon.

    Every second:
        customers place orders,
        products are shipped,
        payments happen,
        returns are processed.

    Thousands of transactions happen continuously.

    Now management asks:
        "How much sales did we make this year?"
        "Which products sold the most?"
        "Which city generated maximum revenue?"

    Can we ask these analytical questions directly on the transactional database?
    Technically yes.
    But practically, it becomes very slow.

    This is where Data Warehousing comes into the picture.

A Data Warehouse is:
    A centralized repository used to store historical data for reporting and analysis.
    It collects data from multiple systems and prepares it for business intelligence.

Simple Example

    Think of a school.
    Operational systems contain:
        Student admissions
        Attendance
        Fee payments
        Exam systems

    The principal wants reports like:
        Pass percentage over 5 years
        Top-performing subjects
        Admission trends

    All this historical analysis happens inside a Data Warehouse.

Characteristics of Data Warehouse

    A Data Warehouse is:
        Subject-Oriented

    Organized around subjects like:
        Sales
        Customers
        Products

    Integrated        
        Data comes from multiple systems.

        Example:
            CRM + ERP + Website.


    Time-Variant
        Stores historical data.
        Example:
            Sales data for the last 10 years.

    Non-Volatile
        Once loaded,
        data is mostly read and analyzed.
        Not updated frequently.


Why Companies Move to Cloud?
    Traditional databases face several problems.

    Problem 1: Scalability
        More users mean:
            Need bigger servers.
            Expensive upgrades.
            Downtime.

    Problem 2: Speed
        Large reports become slow.
        Everyone shares the same resources.

    Problem 3: Flexibility
        Difficult to expand.
        Complex infrastructure management.

    Cloud Advantages
        Cloud provides:
            ✔ Elastic scaling
            ✔ Pay-as-you-use
            ✔ Faster deployment
            ✔ Reduced maintenance
            ✔ Better performance

Part 1: What is Snowflake ?
    Snowflake is cloud-based data warehouse
    Used for storing and analyzing huge amount of data

    Key Features
        No server management.
        Everything handled in the cloud.
        Supports analytics workloads.
        Highly scalable.
        Pay for what you use

    Is Snowflake OLTP or OLAP ?
    OLAP

    Interview Question
        What is Snowflake?
        Snowflake is a cloud-native OLAP data warehouse platform.

Part 2 - Snowflake architecture
    Snowflake has 3 layers:
        Storage layer
        Compute layer
        Cloud Services layer

    Think like:
        Storage = Data Warehouse
        Compute = Workers
        Cloud services = Manager

Easy Analogy
    Think of a factory.
    Storage Layer
        Warehouse building.
        Stores goods.

    Compute Layer
        Workers.
        Do the actual work.

    Cloud Services
        Manager.
        Coordinates everything.

Snowflake Architecture
        Cloud Services
              ↓
      Compute Layer
              ↓
       Storage Layer

Storage Layer
    Stores data.
    Uses cloud storage.
    Examples:
        AWS S3
        Azure Blob
        Google Cloud Storage

Responsibilities
    Data storage.
    Compression.
    Micro-partitions.
    Encryption.

Compute Layer
    Performs calculations.
    Executes queries.
    Processes transformations.

    Uses Virtual Warehouses
        Multiple warehouses can work independently.


Cloud Services Layer
    Acts as the brain.
        Handles:
        Authentication.
        Metadata.
        Security.
        Optimization.
        Query parsing.
        Access control.

Interview Question
    Which layer handles metadata?
    Cloud Services Layer.





Part 3: Virtual warehouses  
    One of Snowflake's best features.
    Compute engine in snowflake


    What is a Virtual Warehouse?
        A Virtual Warehouse is:
        The compute engine of Snowflake.
        It processes queries.

    It runs your queries
    It processes data

    Factory Example
        Imagine workers in a factory.
        Few workers:
            Slow completion.

        Many workers:
            Faster completion.

        Virtual Warehouses work exactly like this.

    Warehouse Sizes
        Snowflake provides sizes such as:
            X-Small
            Small
            Medium
            Large
            X-Large

        and more.

    Features
        Can start anytime.
        Can stop anytime.
        Independent operation.
        Auto suspend.
        Auto resume.
        Parallel execution.

        If query is slow, what should we increase ?
        Warehouse size

Scenario
    Suppose:

    Finance team runs reports.
    Data Science team trains models.
    Marketing team creates dashboards.

    Should everyone share one warehouse?
    No.

    Each team can have its own Virtual Warehouse.
    No impact on one another.



Part 4: Storage and Compute separation
    This is Snowflake's biggest innovation.

    This is the most important feature of Snowflake

    traditional system problem
        Storage + Compute together
        Scaling is difficult

        If workload increases,
        everything must scale.
        Expensive.
        Complex.

    Snowflake
        Storage and compute are seperate
        independent scaling

    Example:
        Data stored in cloud storage
        Compute runs queries

    Benefits
        Scale storage independently
        Scale compute independently
        Better performance
    
    Imagine:
        Storage = Warehouse building
        Compute = Workers

        you can increase workers without changing building

    Why separation is useful ?
        flexibility, scalability

    Interview Question
        Why is Storage-Compute separation useful?
        It provides flexibility and scalability.

Part 5: Micro-partitions
    Snowflake stores data in: Micro-partitions

    Data is automatically divided into small chunks
    Big table -> Split into small pieces

    Faster query
    Efficient scanning

    Features:
        Automatic partitioning
        No manual work required

    Query:
        SELECT * 
        FROM sales
        WHERE year=2024;

    Snowflake scans only relevant partitions.

    Do we need manually create partitions ?
    No


if 100 users run quries:
    what happens ?
        Multiple warehouse handle load
        Snowflake supports concurrent processing efficiently.
        
What is Snowflake ? cloud data warehouse

What is Virtual Warehouse ?
Compute engine

What is Storage and Compute separation ?
    independent scaling

What are micro-partitions ?
    Small data chunks

Why Snowflake is fast ?
    Parallel processing + Partitioning

Today we learned:
    Snowflake architecture
    Virtual warehouses
    Storage vs Compute separation
    Micro-partitions

    This is important for :
        Cloud Data Engineers
        Data warehouse roles

    













SNOWFLAKE ARCHITECTURE – MCQs
    Q1
    What is Snowflake?
    A. OLTP database
    B. Cloud data warehouse
    C. Programming language
    D. Operating system

    Q2
    Snowflake is mainly used for:
    A. Game development
    B. Transaction processing
    C. Data analysis
    D. Web designing

    Q3
    Snowflake follows which type of system?
    A. OLTP
    B. OLAP
    C. Hybrid only
    D. NoSQL only

    Q4
    Which layer stores data in Snowflake?
    A. Compute Layer
    B. Storage Layer
    C. UI Layer
    D. API Layer

    Q5
    Which layer processes queries?
    A. Storage
    B. Compute
    C. Network
    D. Security

    Q6
    Virtual Warehouse in Snowflake is:
    A. Storage unit
    B. Compute engine
    C. UI tool
    D. API

    Q7
    What happens when you increase warehouse size?
    A. Data increases
    B. Speed increases
    C. Storage reduces
    D. Queries stop

    Q8
    Snowflake allows how many virtual warehouses?
    A. Only 1
    B. Only 2
    C. Multiple
    D. None

    Q9
    Storage and Compute in Snowflake are:
    A. Combined
    B. Separate
    C. Fixed
    D. Manual

    Q10
    Main benefit of separation of storage and compute:
    A. Less security
    B. More complexity
    C. Scalability
    D. Less storage

    Q11
    Micro-partitions are:
    A. Large files
    B. Small chunks of data
    C. Tables
    D. Views

    Q12
    Who manages micro-partitions in Snowflake?
    A. User
    B. DBA
    C. Snowflake automatically
    D. Developer manually

    Q13
    Which is TRUE about micro-partitions?
    A. Manual partitioning required
    B. Automatic partitioning
    C. No partitioning
    D. Only row-based

    Q14
    Which feature improves query performance in Snowflake?
    A. Micro-partitions
    B. Text editor
    C. Browser
    D. Keyboard

    Q15
    If 100 users run queries simultaneously:
    A. System crashes
    B. Only one runs
    C. Multiple warehouses handle load
    D. Queries fail

    Q16
    Which layer handles authentication and metadata?
    A. Compute
    B. Storage
    C. Cloud Services
    D. API

    Q17
    Snowflake stores data in:
    A. Local disk
    B. Cloud storage
    C. RAM only
    D. CPU

    Q18
    Virtual warehouse can be:
    A. Deleted only
    B. Started/Stopped
    C. Read-only
    D. Fixed forever

    Q19
    Which is NOT a Snowflake layer?
    A. Storage
    B. Compute
    C. Cloud Services
    D. Application Layer

    Q20
    Snowflake is best suited for:
    A. Small transactions
    B. Data analytics & reporting
    C. Gaming
    D. Mobile apps
