Kafka & Streaming Systems

Learning Objective
    What is Kafka
    Why Kafka is needed
    Kafka Architecture
    Topics & Partitions
    Producers & Consumers
    Real Industry Usage

Why Kafka?

    Issues:
        Applications talked directly to each other.
        Systems tightly coupled
        Hard to scale
        Data loss risk

    Kafka solves this by actinve as a central event streaming platform


Apache Kafka is a distributed event streaming platform used for:
    Real-time data pipelines
    Streaming analytics
    Event-driven systems

Kafka is a high-speed data highway
A distributed message broker
A real-time data buffer

Kafka Architecture
    Producer -> Topic -> Broker -> Consumer

1. Producer

    Producer = Application that sends data to Kafka

    Swiggy app sending order events
    Banking app sending transaction events

2. Broker
    Broker = Kafka Server

    Kafka cluster can have multiple brokers

    Why multiple ?
        scalability
        fault tolerance
        high availability


3. Topic
    Topic = Logical channel where data is stored

    order
    payments
    delivery_updates
    logs

    topic like a folder

4. Partitions  
    Each topic is divided into partitions
    Why partitions:
        Partition 0
        Partition 1 
        Partition 2

        Each partition stores message in order




            Producer
                |
         ----------------
         |    orders    |
         ----------------
          |      |      |
        P0      P1     P2
          |      |      |
        Broker  Broker  Broker
                |
             Consumers


Concepts:
    Event / Message
        Small unit of data sent to Kafka.

        {
            "order_id":101,
            "user_id":55,
            "amount":450
        }


    Offset
        Each message inside partition has unique number called offset

        Message 1 -> Offset 0
        Message 2 -> Offset 1

        Consumers  track offsets to avoid re-reading

    Consumer Group
        Multiple consumers sharing load

        if topic has 3 partitions:
            Consumer 1 reads P0
            Consumer 2 reads P1
            Consumer 3 reads P2

            This enables paralle consumption

        
    Food Delivery App
        Users places Order
        Producer sends event to Kafka
        Kafka stores in topic "orders"
        Spark Streaming consumes
        Updates dashboard in real time

    Why companies love kafka

        distributed - scalable
        partitioned - parallel processing
        durable     - data not lost
        high throughput - millions messages / sec

    Kafka = Post Office

        Producer = Person sending letters
        Topic = Letter category
        Partition = Mailbag
        Consumer = Person receiving letters

Q1: What is Kafka?

Distributed event streaming platform used for real-time pipelines.

Q2: What is a Topic?

Logical channel where events are stored.

Q3: Why partitions are used?

To enable parallel processing and scalability.

Q4: What is offset?

Unique id for message inside partition.

Q5: What is consumer group?

Group of consumers sharing partitions for load balancing.

Q6: Can two consumers read same partition?        

In same group →  No
In different groups →  Yes

Is Kafka a database?
    No.
    It is a streaming platform (but stores data temporarily).

Does Kafka process data?
    No.
    Kafka stores and moves data.

Processing done by:
    Spark Streaming
    Flink
    Applications


Today learned:
    Kafka architecture
    Topics & partitions
    Producers & consumers
    Offsets & consumer groups
    Industry usage