

Kafka Optimization
    1. Partition Strategy
    2. Throughput Tuning
    3. Retention Policy
    4. Offset Management
    5. Real-world optimization techniques

1. Partition Strategy
    What is Partitioning?
        Kafka splits a topic into partitions to allows:
            Parallel processing
            High throughput
            Scalability
        
        Topic:  orders
            partition 0 -> Order 1, Order 4, Order 7
            partition 1 -> Order 2, Order 5, Order 8
            partition 2 -> Order 3, Order 6, Order 9

    Rule 1: More partitions = More parallelism
        Multiple consumers can process data simultaneously.
        Too many partition = overhead
        Suppose 3 consumers exist.
            Consumer 1 → Partition 0
            Consumer 2 → Partition 1
            Consumer 3 → Partition 2

    Instead of one consumer processing:

        9 orders in 9 seconds

        three consumers process:

        9 orders in 3 seconds

        This increases performance

    Rule 2: Partition Key
        Kafka distributes data based on a key
            key = customer_id

        Same customer data goes to same partition
        Maintains order

        Producer sends:
            CustomerID = 101
            CustomerID = 102
            CustomerID = 101
    
    Kafka uses:
        partition = hash(key) % number_of_partitions
        Suppose 3 partitions exist.
            hash(101)%3 → Partition 2
            hash(102)%3 → Partition 0
            hash(101)%3 → Partition 2

    Rule 3: Avoid Data Skew
        Bad: All data goes to one partition
        Good: Even distribution across partitions


    Q: How do you decide number of partitions?
        Data Volume
        Consumer count
        Throughput requirements

2. Throughput Tuning
    What is Througput ?
        Number of messages processed per second

        How to increase Throughput ?
            Producer Optimizations
                batch.size=16384
                linger.ms=5
                compression.type=snappy

            Consumer Optimizations
                fetch.min.bytes=50000  [ waits till this much data available 50KB ]
                max.poll.records=500

                Fetch more data per request
                Reduce polling overhead

            Broker Optimizations
                num.network.threads=3  [ handles network request]
                num.io.threads=8  [ more threads improve disk utilization ]
            
            Small messages -> slow
            Batch messages -> fast

Part 3 - Retention Policy    
    What is Retention ?
        How long Kafka stores data

    Why important ?
        Kafka is not permanent storage

        Old data must be deleted to save space.

    Types of Retention
        Time-based
            retention.ms=604800000
            Data kept for 7 days

        Size-based
            retention.bytes=1073741824

            Max 1GB partition

    Example
        Topic: orders
        Data older than 7 days -> deleted automatically

        What happens when retention limit reached?
        Old data is deleted

Offset Management
    What is Offset?
        Each message has a unique position inside partition

    Why Offset important ?
        Consumer uses offset to:
            Track progress
            Resume after failure
            Avoid duplicate processing
        
    Offset Types:
        Auto Commit
            Kafka automatically commits offsets
            enable.auto.commit=true

            Easy        

        Manual Commit   
            commitSync()

            More Control
            Reliable
        
        Consumer crashes:
            Kafka restarts from last commited offset


Real Production Scenario

    Example: Food Delivery System
        1. Orders go to Kafka
        2. Spark consumes data
        3. Offset tracked
        4. If crash -> restart from last processed record

    Used in systems like:
        Swiggy
        Zomato

Questions
    Q1  Why partitiong is important ?
        Parallel processing

    Q2 What causes data skew ?
        Uneven key distribution

    Q3 Why batching improves performance ?
        Reduces network overhead

    Q4 What is offset lag ?
        Difference between produced and consumed data

Task 1 - Create Topic with Partitions
    [ c:\vat\kafka ]
    bin\windows\kafka-topics.bat --create --topic big_orders --bootstrap-server localhost:9092 --partitions 5 --replication-factor 1 

Task 2 - Describe Topic
    Observe Partitions:
    bin\windows\kafka-topics.bat --describe --topic big_orders --bootstrap-server localhost:9092

Task 3 - Change Retention
    Data will expire in 1 minute
    bin\windows\kafka-configs.bat --bootstrap-server localhost:9092 --entity-type topics --entity-name big_orders --alter --add-config retention.ms=60000

Task 4 - Check Consumer Lag
    bin\windows\kafka-consumer-groups.bat --bootstrap-server localhost:9092 --describe --group group1

Task 5 - Produce High Volume Data
    Send many messages quickly and observe performance


