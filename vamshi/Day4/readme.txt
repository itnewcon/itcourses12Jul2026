Kafka + Elasticsearch + Replication

Today we will cover streaming, search, and data movement using Kafka, Elasticsearch, 
and replication strategies

These components are widely used in real-time data pipelines and production systems.

Part 1 - Kafka (Streaming)
    Apache Kafka is a distributed streaming platform used to handle real-time 
    data pipelines.

    It allows producers to send data and consumers to read data asynchronously.

Broker -> Kafka Server
Topic -> Logical Channel
Partition -> splits topic for scalability


Kafka - In newer version of Apache Kafka, ZooKeeper is removed and replaced by KRaft mode.


Step 1: Start Kafka Services
