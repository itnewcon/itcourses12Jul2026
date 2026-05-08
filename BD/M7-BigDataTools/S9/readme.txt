Deploying Big Data Workload on Cloud
    Today we will learn how to deploy big data workloads on cloud platforms like AWS, GCP, or AZure.

What is Deployment ?
    Deployment means moving your data and code from a local system to a cloud 
    platform to run jobs and get results.

    Steps:
        1. Upload Data - Move raw datasets to cloud storage (S3, Azure Blob, GCS)
        2. Process Data - Use Spark / EMR / Dataflow to analyze data
        3. Store Results - Save processed data back to cloud storage or database.


    Example:
        Imagine you have 10 million rows of sales data
        
        You can't process it locally -> Upload to cloud -> Run Spark job -> Store results
        -> Visualize / use later.

    Example:
        Imagine a company has 50 million customer transaction in CSV files.

        Processing locally would take hours or might crash your computer

        Instead:
            Upload all file to S3 bucket
            Run a Spark job on EMR to calculate total sales per product.
            Save the output to another S3 folder for reporting

        

Why Deployment is important
    Scalability - Process large datasets without worrying about your local machines memory or CPU.
    Collaboration - Team members can access data and results from anywhere.
    Cost Efficiency - Pay only for what you use in the cloud.
    Reliability - cloud services like AWS, GCP, and Azure are highly available.    


Key Terms:
    Deployment -> Moving data and code to cloud for execution
    Cloud Storage -> Remote place to store raw or processed data (S3, Blob, GCS)
    EMR -> AWS managed Hadoop/Spark cluster for processing
    Dataflow -> GCP managed big data processing service
    HDInsight -> Azure managed Hadoop/ Spark Service

Recap:
    Deployment = Upload -> Process -> Store
    Key Cloud Services: AWS S3 + EMR
                        GCP Cloud Storage + DataFlow
                        Azure Blob + HDInsight
    

Hands on Lab.
Goal: we will upload a dataset to S3, run a Spark job on EMR, and save the results back.
This will give hands-on experience with all deployment steps we just discussed.




Prerequisites:
    AWS account - signup at amazon.com
    Dataset file - sales.csv
    VSCode/ terminal - for SSH access to EMR.


Ste 1: Sample Dataset
    Create a CSV file sales.csv :
    Save this file locally...

        Product,Month,Sales,Region
        Laptop,Jan,50000,North
        Mobile,Jan,30000,South
        Tablet,Jan,20000,East
        Laptop,Feb,60000,North
        Mobile,Feb,35000,South
        Tablet,Feb,25000,East
        Laptop,Mar,70000,North
        Mobile,Mar,40000,South
        Tablet,Mar,30000,East


Step 2: Create S3 Bucket    
    1. Log in to AWS Console
    2. Go to Services -> S3 -> Create bucket
    3. Enter Bucket name: bigdata-demo-bucket (must be unique globally)
    4. Choose Region: closest to you
    5. Click Create bucket

Step 3: Upload Dataset to S3
    1. Click on the bucket you just created
    2. Click Upload -> Add files -> select sales.csv
    3. Click Upload

Step 4: Launch EMR Cluster
    Go to Services -> EMR -> Create Cluster -> Quick cluster
    Under Software Configuration, select:
        Hadoop
        Spark
    Under Hardware, choose t3.medium or free-tier eligible instance

    Key Pair:
        Create a new key pair: emr-key.pem
        Download it and keep it safe.
        You will need it to SSH into the cluster.
    
    Click Create cluster.

    Wait 5 or 10 minutes for the cluster to be ready.

Step 5: Connect to EMR Cluster (SSH)
    Once the cluster is ready, note Master public DNS
    Open terminal / Open Git Bash [ Windows download git ]
    Change permissions of key:
        chmod 400 emr-key.pem

    SSH into cluster:
        ssh -i "emr-key.pem" hadoop@<Master_public_DNS>

    replace <Master_public_DNS> with your cluster's Master DNS

Step 6: Start PySpark

        pyspark

    This opens Spark shell on the cluster

Step 7: Read CSV from S3 in Spark
    from pyspark.sql import SparkSession
    spark = SparkSession.builder.appName("BigDataDemo").getOrCreate()

    df = spark.read.csv("s3://bigdata-demo-bucket/sales.csv",header=True,inferSchema=True)

    df.show(5)

    Output:
        You should see:
        +-------+-----+-----+------+
        |Product|Month|Sales|Region|
        +-------+-----+-----+------+
        | Laptop|  Jan|50000| North|
        | Mobile|  Jan|30000| South|

















