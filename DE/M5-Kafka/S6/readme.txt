This is our final Session and it combines everything:
    Kafka + PySpark + Real-Time Processing
    Log Processing System
    Event-Driven Pipeline
    End-to-End Pipeline

    This is exactly how systems work in companies like

Real-Time Streaming Case Study

Project: Log Processing System
    We will simulate:
        Application logs
        Send logs to Kafka
        Process using PySpark
        Save processed data


    Architecture
        VSCode App -> Kafka -> Spark Streaming -> Output Storage

        Log Event -> Kafka Topic -> Spark -> Filter Error logs -> Save

    
What you Need
    Make sure:
        Kafka installed (Kraft mode alredy done)
        Python installed
        PySpark installed
        VSCode installed

    Java: java --version
          java version "17.x.x"

    Python: python --version
            Python 3.10.x

    PySpark: pyspark --version
            Version: 3.5.x

    ApacheKafka: cd c:\vat\kafka
    Run: bin\windows\kafka-topics.bat --version
         3.5.x

    Scala: 2.12

    Spark-Kafka Connector [ without his your code will fail ]
        spark-submit --packages org.apache.spark:spark-sql-kafka-0-10_2.12:3.5.0 streaming_app.py


    Compatibility Matrix:
        Component	Version
        Java	11 / 17
        Python	3.8–3.11
        Spark	3.5.x
        Kafka	3.5.x
        Scala	2.12




    Example:
    PS C:\vat\SW\CO\DE> java --version
    java 17.0.12 2024-07-16 LTS
    Java(TM) SE Runtime Environment (build 17.0.12+8-LTS-286)
    Java HotSpot(TM) 64-Bit Server VM (build 17.0.12+8-LTS-286, mixed mode, sharing)
    
    PS C:\vat\SW\CO\DE> python --version
    Python 3.11.0
    
    PS C:\vat\SW\CO\DE> pyspark --version
    WARNING: Using incubator modules: jdk.incubator.vector
    Welcome to
        ____              __
        / __/__  ___ _____/ /__
        _\ \/ _ \/ _ `/ __/  '_/
    /___/ .__/\_,_/_/ /_/\_\   version 4.0.0
        /_/

    Using Scala version 2.13.16, Java HotSpot(TM) 64-Bit Server VM, 17.0.12
    Branch HEAD
    Compiled by user wenchen on 2025-05-19T07:58:03Z
    Revision fa33ea000a0bda9e5a3fa1af98e8e85b8cc5e4d4
    Url https://github.com/apache/spark
    Type --help for more information.
    
    PS C:\vat\SW\CO\DE> cd C:\vat\kafka\
    PS C:\vat\kafka> bin\windows\kafka-topics.bat --version
    3.9.1


    Need to update pyspark 3.5.0
    Create VENV and activate
     python -m venv venv
     venv/scripts/activate
     python -m pip install pyspark==3.5.0



    Requirements:
        Java, Kafka, Python, PySpark and VSCode

    Install libraries:
        python -m pip install kafka-python

    Start Kafka : cd c:\vat\kafka
        bin\windows\kafka-server-start.bat config\kraft\server.properties
             Kafka Server started (kafka.server.KafkaRaftServer)

    Start Producer (Send logs)
        bin\windows\kafka-console-producer.bat --topic logs --bootstrap-server localhost:9092


    RUN:        
        Step 2 — Set correctly in PowerShell
            $env:PYSPARK_PYTHON="C:\vat\SW\CO\DE\M5-Kafka\S6\ksparkstreaming\venv\Scripts\python.exe"
            $env:PYSPARK_DRIVER_PYTHON="C:\vat\SW\CO\DE\M5-Kafka\S6\ksparkstreaming\venv\Scripts\python.exe"
        Step 3 — Run again
            venv\Scripts\spark-submit --packages org.apache.spark:spark-sql-kafka-0-10_2.12:3.5.0 streaming_app.py


