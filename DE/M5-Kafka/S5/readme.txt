This is your Final Session and it combines everything:
    Kafka + PySpark + Real-Time Processing
    Log Processing System
    Event-Driven Pipeline
    End-toEnd Architecture

    This is exactly how systems work in companies.

Real-Time Streaming Case Study
Project: Log processing System
    Application logs
    Send logs to Kafka
    Process using PySpark
    Save Processed data

Architecture 
    VS Code App → Kafka → Spark Streaming → Output Storage

    Log Event -> Kafkat Topic -> Spark -> Filter Error logs -> Save

What you need
    Kafka installed
    Python installed
    PySpark Installed
    VSCode installed


Step 1 - Project Setup 
    realtime_project
        streaming_app.py


Step 2 - Start Kafka Server
    Navigate to Kafka
    C:\Users\kccvi>cd c:\vat\kafka

    Start Kafka Server - Terminal 1
    c:\vat\kafka>bin\windows\kafka-server-start.bat config\kraft\server.properties    
        Kafka Server started (kafka.server.KafkaRaftServer)

Step 3 - Create Topic - Terminal 2
    Navigate to Kafka
    C:\Users\kccvi>cd c:\vat\kafka

    bin\windows\kafka-topics.bat --create --topic logs --bootstrap-server localhost:9092 --partitions 2 --replication-factor 1


    Example:
        C:\Users\kccvi>cd c:\vat\kafka

        c:\vat\kafka>bin\windows\kafka-topics.bat --create --topic logs --bootstrap-server localhost:9092 --partitions 2 --replication-factor 1
        Created topic logs.


STEP 4 — Start Producer (Simulate Logs)

    Open Terminal 3:
        bin\windows\kafka-console-producer.bat --topic logs --bootstrap-server localhost:9092

    Now type logs like:
        INFO User logged in
        ERROR Payment failed
        INFO Order placed
        ERROR Database connection failed

    This simulates real application logs.



PS C:\vat\SW\CO\DE\M5-Kafka\S5> cd .\realtime_project\
navigate to project folder

PS C:\vat\SW\CO\DE\M5-Kafka\S5\realtime_project> python -m venv venv
Installing VENV

PS C:\vat\SW\CO\DE\M5-Kafka\S5\realtime_project> .\venv\Scripts\activate
Activate VENV

Install Required Libraries
(venv) PS C:\vat\SW\CO\DE\M5-Kafka\S5\realtime_project> python -m pip install pyspark    

Install Kafka Support
    PySpakr needs Kafka Connector
        python -m pip install kakfa-python

spark-submit `
--packages org.apache.spark:spark-sql-kafka-0-10_2.12:3.5.0 `
--conf spark.pyspark.python="C:\vat\SW\CO\DE\M3\S14\spark_first_app\venv\Scripts\python.exe" `
--conf spark.pyspark.driver.python="C:\vat\SW\CO\DE\M3\S14\spark_first_app\venv\Scripts\python.exe" `
streaming_app.py

