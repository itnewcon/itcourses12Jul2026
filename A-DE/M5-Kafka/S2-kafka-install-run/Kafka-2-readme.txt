Kafka Hands-On

Learning Objectives
    Install Kafka
    Start Zookeeper
    Start Kafka Broker
    Create Topic
    Produce Messages
    Consume Messages
    Understand Consumer Groups

Companies like Uber and Netflix use similar setups

Prerequisites

    Before installing Kafka, make sure:
        Java Installed
            java --version

Kafka 3+ KRaft Setup    
    Download Kafka 3+ [ 3.9.1 ]
        Go to: download kafka [ latest stable binary ]
        Extract Zip file.
        C:\kafka
            Inside you will see:
                bin\
                config\
                libs\

            Newer versions (Kafka 3+) support KRaft mode (without Zookeeper)
            KRaft = Kafka Raft Metadata Mode
            Kafka only (self-managed metadata using Raft protocol)
            Producer → Kafka Broker (Metadata inside) → Consumer
            Kafka now manages its own cluster metadata.

        Why Remove ZooKeeper?
            Old (ZooKeeper Mode)
                Producer → Broker → ZooKeeper → Consumer
            Old Architecture Problems:
                Extra service to manage
                Complex setup
                Scaling issues
                Operational overhead            

    We will do single-node local setup.


Cluster ID
    In KRaft mode, we must generate a cluster ID.

    > Edit server.properties (KRaft Config)   
        Create first data folder in kafka 
        Then modify server.properties inside config and add : 
            log.dirs=C:\\vat\\kafka\\data
        also modify server.properties inside kraft folder and add or update : log.dirs=C:\\vat\\kafka\\data

    > Generate Cluster ID
        CMD inside kafka folder
            bin\windows\kafka-storage.bat random-uuid

            Output:
                asdf30df0-2asdf

                copy this value
        
        We need to create data folder inside kafka

    > Format Log Directories - Storage Directories
       RUN: bin\windows\kafka-storage.bat format -t pm5N0xK-RNGayWHHdJlkLg -c config\kraft\server.properties

        Note: If you get errors Invalid Cluster ID
            then it means your data directory already formatted with different clusterID
            Remove data folder and recreate again.

        Now the data folder will contain metadata files.

    ***********************    
    So Far...

        PS C:\vat\SW\CO\DE> java --version
        java 17.0.12 2024-07-16 LTS
        Java(TM) SE Runtime Environment (build 17.0.12+8-LTS-286)
        Java HotSpot(TM) 64-Bit Server VM (build 17.0.12+8-LTS-286, mixed mode, sharing)
        PS C:\vat\SW\CO\DE> cd C:\vat\kafka\
        PS C:\vat\kafka> bin\windows\kafka-storage.bat random-uuid
        pm5N0xK-RNGayWHHdJlkLg

        PS C:\vat\kafka> bin\windows\kafka-storage.bat format -t pm5N0xK-RNGayWHHdJlkLg -c config\kraft\server.properties
        Formatting metadata directory C:\vat\kafka\data with metadata.version 3.9-IV0.

    ***************

> Start Kafka Server
    Run: bin\windows\kafka-server-start.bat config\kraft\server.properties
        KafkaServer started
    
    Kafka is now running.

    Example:
        PS C:\vat\kafka> bin\windows\kafka-server-start.bat config\kraft\server.properties

> Create Topic
    Open new terminal.
        cd C:\kafka            

        > bin\windows\kafka-topics.bat --create --topic orders --bootstrap-server localhost:9092 --partitions 3 --replication-factor 1
            Created topic orders

        Example: 
            PS C:\vat\kafka> bin\windows\kafka-topics.bat --create --topic orders --bootstrap-server localhost:9092 --partitions 3 --replication-factor 1
            Created topic orders.

> List Topics
    > bin\windows\kafka-topics.bat --list --bootstrap-server localhost:9092

    Example:
        PS C:\vat\kafka> bin\windows\kafka-topics.bat --list --bootstrap-server localhost:9092
        orders

> Produce messages - Terminal 1
    Run:
        bin\windows\kafka-console-producer.bat --topic orders --bootstrap-server localhost:9092            

    Example:
        PS C:\vat\kafka> bin\windows\kafka-console-producer.bat --topic orders --bootstrap-server localhost:9092
        >order1:101:pizza:medium:10$         

> Consumer Messages - Terminal 2
    > bin\windows\kafka-console-consumer.bat --topic orders --from-beginning --bootstrap-server localhost:9092

    Example:
        PS C:\vat\kafka> bin\windows\kafka-console-consumer.bat --topic orders --from-beginning --bootstrap-server localhost:9092
        order1:101:pizza:medium:10$

Kafka working successfully        

Final Architecture (Local Machine)
    Producer
        ↓
    Kafka Broker (KRaft Mode)
        ↓
    Topic: orders
        ↓
    Consumer

Common Mistakes:
    Port already in use
        Fix:
            change ports in server.properties


What You Learn in This Session
    Kafka installation
    KRaft architecture
    Configure server.properties
    Create data storage
    Produce messages
    Consume messages    