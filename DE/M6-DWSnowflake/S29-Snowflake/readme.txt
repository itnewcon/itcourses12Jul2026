Data Warehousing
OLAP systems
Fact and Dimension
SCD

We move to a modern cloud data warehouse: Snowflake

Why do companies move from traditional databases to cloud ?
    Scalability, Speed and Flexibility

Part 1: What is Snowflake ?
    Snowflake is cloud-based data warehouse
    Used for storing and analyzing huge data

    No need to manage servers
    Everything is handled in cloud

    Is Snowflake OLTP or OLAP ?
    OLAP

Part 2 - Snowflake architecture
    Snowflake has 3 layers:
        Storage layer
        Compute layer
        Cloud Services layer

    Think like:
        Storage = Data Warehouse
        Compute = Workers
        Cloud services = Manager


Part 3: Virtual warehouses  
    Compute engine in snowflake

    It runs your queries
    It processes data

    Like workers in factory: more workers faster work

    Types:
        Small
        Medium
        Large

    Features:
        Can start/stop anytime
        Multiple warehouses can run parallel
        No impact on each other

        If query is slow, what should we increase ?
        Warehouse size

Part 4: Storage and Compute separation

    This is the most important feature of Snowflake

    traditional system problem
        Storage + Compute together
        Scaling is difficult

    Snowflake
        Storage and compute are seperate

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
