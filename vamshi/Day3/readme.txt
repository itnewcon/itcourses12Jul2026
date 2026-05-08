Hive, Impala, HBase
    Today we will focus on the data layer in Hadoop, which includes Hive, Impala and HBase

    These tools are used to store, query and process data efficiently in a distributed environment.


Part 1 : Hive
    Hive is a data warehouse tool used to query large datasets stored in HDFS 
    using SQL-like language called HiveQL

    Key Concepts:
    Metastore
            Stores metadata like table schema, location, partitions.    
    Partitions
            Used to divide large tables into smaller chunks for faster query.    
    File Formats
        ORC → optimized for Hive
        Parquet → columnar + fast

    In my project, i used hive for batch processing and optimized queries using partitioning and ORC format.


    Start hive
        hive

    Create Database
        CREATE DATABASE training;
        USE training

    Create Table
        CREATE TABLE sales(
            id INT,
            name STRING,
            amount INT,
            country STRING
        )

        ROW FORMAT DELIMITED
        FIELDS TERMINATED BY ',';

    Crate Sample File
        nano sales.csv
        1,John,100,India
        2,Alice,200,US
        3,Bob,150,India

    Upload to HDFS
        hdfs dfs -mkdir /data
        hdfs dfs -put sales.csv /data

    Load Data into Hive
        LOAD DATA INPATH '/data/sales.csv' INTO TABLE sales;

    Query Data
        SELECT * FROM sales;


Part 2: Impala
    Impala is a real-time query engine that provides fast SQL queries on Hadoop.

    Hive -> Batch (slower)
    Impala -> Real-time (faster)

    impala-shell

    SELECT * FROM training.sales;

    In my project we used impala for low-latency queries where fast response was required.

Part 3: HBase
    HBase is a NoSQL distributed database used for real-time read and write operations.

    Components
        Table -> Data Storage
        Column family -> Group of columns
        RegionServer -> Handles data

    In my project, we used HBase for real-time data access and handled snapshots,
    replication and indexing.

    Step 1: Start HBase Shell
        hbase shell

    Step 2: Create Table
        create 'empt', 'info'

    Step 3: Insert Data
        put 'emp', '1', 'info:name','John'
        put 'emp','1', 'info:salary','5000'

    
    Step 4: read Data
        get 'emp', '1'

    Step 5: Scan Table
        scan 'emp'

Hive vs Impala
        Hive is used for batch processing and supports large-scale ETL workloads, 
        while Impala is used for low-latency, real-time queries.      

When to Use HBase?
        HBase is used when we need fast random read/write access, 
    such as real-time applications.              

Partitioning vs Bucketing
    Partitioning → splits data by column (e.g., country)
    Bucketing → splits data into fixed number of files

Summary:
    Hive for batch queries
    Impala for fast queries
    HBase for real-time data

    These tools form the data layer in Hadoop ecosystem

Explain HBase Architecture
    HBase follows a master-slave architecture.

    HMaster → manages cluster (region assignment, load balancing)
    RegionServer → handles read/write requests
    ZooKeeper → manages coordination and failover
    HDFS → stores actual data

    Data is divided into regions, and each region is served by a RegionServer.    

What Happens During a Write Operation?

    When a client writes data:

    Request goes to RegionServer
    Data is first written to WAL (Write Ahead Log) for durability
    Then written to MemStore (memory)
    When MemStore is full → flushed to HDFS as HFiles

    This ensures both performance and fault tolerance    

What Happens During Read Operation?

    During read:

    Client contacts ZooKeeper → gets RegionServer
    RegionServer checks:
    MemStore (latest data)
    BlockCache
    HFiles in HDFS

    Data is returned after merging results    

4. What is WAL?
    WAL (Write Ahead Log) is used to ensure data durability.
    Before writing data to memory, it is logged in WAL so that in case of failure, data can be recovered.    

5. What is Compaction?
    Compaction is the process of merging smaller HFiles into larger ones to improve read performance.    
    Types:
        Minor Compaction → small files merge
        Major Compaction → removes deleted/expired data

6. What is Region Splitting?
    When a region becomes too large, it is automatically split into two regions and distributed across RegionServers for load balancing.    

7. Scenario: RegionServer Goes Down
    In my project:
        ZooKeeper detects failure
        HMaster reassigns regions to other RegionServers
        WAL is replayed to recover data
        System continues without data loss   

8. Scenario: Slow HBase Performance
    I follow:
        Check RegionServer metrics
        Check compaction backlog
        Check MemStore size
        Check GC logs
        Optimize:
        BlockCache
        Region size
        Compression

    Then tune accordingly    

9. What is BlockCache?
    BlockCache is used to cache frequently accessed data in memory to improve read performance.    

10. What is MemStore?
    MemStore is an in-memory buffer where data is written before being flushed to disk.    

11. What is HFile?
    HFile is the file format used by HBase to store data in HDFS.    

12. What is Row Key Design?
    Row key design is critical for performance.

    Good practices:
        Avoid sequential keys (hotspotting)
        Use salted or hashed keys
        Ensure even data distribution  

13. What is Hotspotting?
    When all writes go to a single RegionServer due to poor row key design, causing performance issues.    

14. What are HBase Snapshots?
    HBase snapshots are point-in-time copies of tables used for backup and recovery without downtime.    

15. HBase Replication
    HBase replication is used to copy data between clusters for disaster recovery.    

16. Global vs Local Index
        Local Index → stored in same region
        Global Index → stored separately, used for fast lookup

17. How HBase Handles Deletes?
        HBase does not delete data immediately. It marks data using tombstones and removes it during compaction.    

18. Why HBase Over RDBMS?
        HBase is preferred for:
            Massive data
            Real-time access
            Horizontal scalability

        Unlike RDBMS, it does not support joins but provides high performance.    

19. HBase vs Hive
        HBase → real-time
        Hive → batch

20. How Do You Monitor HBase?
    In my project, I used Cloudera Manager to monitor:
        RegionServer health
        Read/write latency
        Compaction status
        Heap usage

        And configured alerts for proactive monitoring. 






1. How do you monitor HBase cluster?
    In my project, I used a combination of UI and commands.

    Monitoring via **Cloudera Manager dashboard
    HBase Web UI
    Linux and HBase shell commands for real-time checks
2. Check HBase Status
    status

    This command shows number of RegionServers and their status.

3. List Tables
    list

    Used to check available tables

4. Table Status / Region Info
    status 'detailed'

    Shows:
        Regions
        Servers
        Load

5. Check Table Data
    scan 'table_name'

    Used for quick validation

6. Get Specific Row
    get 'table_name', 'rowkey'

7. Check RegionServer Process (Linux)
    jps

    Look for:
        HMaster
        HRegionServer

8. Check HBase Logs
    cd $HBASE_HOME/logs
    ls -ltr

    Used for troubleshooting

9. Check Port / Service
    netstat -tulnp | grep 16010

    HBase Master UI port

10. Check Disk Usage (Important)
    hdfs dfs -du -h /hbase

    Shows HBase data usage in HDFS

11. Check Cluster Health via Web UI
    Open browser:
        http://<IP>:16010

    Shows:
        RegionServers
        Load
        Requests/sec

12. Check Compaction
    status 'detailed'

    Look for compaction status

13. Check WAL Files
    hdfs dfs -ls /hbase/WALs
14. Check HBase Service
    ps -ef | grep hbase
15. Restart HBase
    stop-hbase.sh
    start-hbase.sh

Scenario-Based Question

    How do you check if HBase is running?
        I check using:

        jps to verify HMaster and RegionServer
        status in HBase shell
        Cloudera Manager dashboard
        HBase Web UI

        This gives a complete health overview.

    How do you monitor performance?
        I monitor:

        Read/write latency
        RegionServer load
        Compaction
        Heap usage

        Using Cloudera Manager and logs.

How do you troubleshoot HBase issue?
    I follow:
        Check HBase shell status
        Check logs
        Check RegionServer health
        Check HDFS
        Identify root cause and fix           