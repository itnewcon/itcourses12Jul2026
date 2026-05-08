Session 1 - Introduction to Big Data Analytics

Part 0 : Introduction to Big Data
    How much data do you think is generated in one minute on the internet ?

    Millions of Google searches
    Thousands of videos uploaded on YouTube
    Millions of messages sent on WhatsApp
    Online purchases, banking transactions, GPS signals

    This massive amount of data is called Big Data

Part 1 - What is Big Data ?
    Big Data referes to extremely large and complex datasets that can not be processed
    efficiently using traditional data processing tools like normal databases

    traditional data -> Structured -> Small -> Manageable 
    Big Data -> Huge -> Complex -> Fast Moving

    Earlier, companies used relational databases RDBMS

    But today:
        Social media generates unstructured data.
        Sensors generate streaming data.
        E-commerce generates transactional logs.

        traditional systems can not handle this scale efficiently.

Part 2: The 5 V's of Big Data
    Volume
        Refers to the size of data.
        Measured in TB, PB, EB.
        Example: Facebook stores petabytes of user data.

    Velocity
        Speed at which data is generated.
        Example: Stock market transactions happen in milliseconds.
        Real-time data streams.

    Variety
        Different types of data.
            Structured (tables)
            Semi-structured (JSON, XML)
            Unstructured (images, videos, text)

    Veracity
        Data quality and reliability.
        Example: Fake reviews, noisy sensor data   

    Value
        The most important V.
        Data is useful only if it generates insights and business value.


    Which V do you think is most important for business?


Part 3: Traditional Data vs Big Data  

    Traditional Data	    Big Data
    GB level	            TB–PB level
    Structured	            Structured + Unstructured
    Centralized	            Distributed
    RDBMS	                Hadoop / Spark    

    Traditional systems:
        Store data in one server.
        Process sequentially.

    Big Data systems:
        Store data across multiple machines.
        Process in parallel.

Part 4: Big Data Ecosystem Overview
    Now let’s see the tools that make Big Data possible
    Data Storage
        HDFS (Hadoop Distributed File System)         
    
    Data Processing
        Hadoop MapReduce
        Apache Spark

    Data Querying
        Hive
        Spark SQL

    Data Visualization
        Tableau
        Power BI        

    Big Data systems use distributed computing, meaning:

        Data is split into parts.   
        Processed across multiple machines.
        Results combined.

    we understood what Big Data is and why traditional systems fail

Part 5 - Big Data Analytics Lifecycle
    Now let’s understand how companies actually use Big Data
        Data Collection
        Data Storage
        Data Processing
        Data Analysis
        Visualization & Decision Making

    Data Collection
        Sources: Social media, IoT sensors, apps, transactions.
    
    Data Storage
        Stored in distributed file systems.

    Data Processing
        Cleaning, filtering, transforming.

    Data Analysis
        Applying Machine Learning models.

    Visualization
        Dashboards, reports.

    Netflix collects viewing history → stores it → analyzes behavior → recommends movies.


Part 6: Introduction to Apache Spark
    Now we move to one of the most important Big Data tools — Apache Spark

    Apache Spark is:
        Open-Source
        Distributed computing framework
        Faster than Hadoop MapReduce
    
    Features:
        In-memory processing
        Distributed computing
        Supports SQL, ML, Graph processing

    Why Spark is popular
        100x faster than traditional mapreduce
        Easy APIs in Python, Scala, Java

Part 7: Spark Architecture
    Driver Program
        ↓
    Cluster Manager
        ↓
    Worker Nodes (Executors)


    Driver
        Main program.
        Controls execution.

    Cluster Manager
        Allocates resources
    
    Executors
        Perform actual tasks
        Run on worker nodes

    User writes Spark code.
    Driver divides tasks.
    Tasks sent to executors.
    Executors process data in parallel.
    Results sent back to driver.

    Parallel processing = Faster computation.

Part 8: Real-world Use Case
    E-commerce
        Product recommendations
        Customer segmentation

    Banking
        Fraud detection
        Risk analysis

    Healthcare
        Disease prediction
        Patient monitoring

    Social Media
        Sentiment analysis
        Trend detection

Today we learned:

    What Big Data is
    The 5 V’s
    Why traditional systems fail
    Big Data ecosystem
    Analytics lifecycle
    Introduction to Apache Spark
    Spark architecture

1. Big Data is mainly characterized by:

A) Small structured datasets
B) Large and complex datasets
C) Only relational databases
D) Manual data entry

2. Which of the following is NOT one of the 5 V’s of Big Data?

A) Volume
B) Velocity
C) Variety
D) Visualization

3. Which “V” of Big Data refers to the speed of data generation?

A) Volume
B) Veracity
C) Velocity
D) Value

4. Traditional databases mainly handle:

A) Unstructured data
B) Semi-structured data
C) Structured data
D) Streaming data

5. Which system stores data in a distributed manner across multiple machines?

A) RDBMS
B) Excel
C) Distributed File System
D) Single-server database

6. Which of the following is a Big Data processing framework?

A) MS Word
B) Apache Spark
C) MySQL
D) PowerPoint

7. In Spark architecture, the component that controls execution is:

A) Executor
B) Worker Node
C) Driver
D) Cluster

8. Executors in Spark are responsible for:

A) Writing code
B) Allocating resources
C) Performing actual data processing tasks
D) Installing software

9. Which of the following is an example of unstructured data?

A) Excel table
B) Database table
C) Video file
D) CSV file

10. The main advantage of Apache Spark over traditional MapReduce is:

A) Slower processing
B) In-memory computation
C) Single-node processing
D) Manual execution