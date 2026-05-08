Final Project & Recap
    Upload data to Cloud
    Process data
    Visualize Results

Today we will apply everything we learned in this module,
We will build a complete end-toend Big Data pipeline.
    Upload data
    Process using Spark
    Visualize results

Project TItle
    Sales Data Analysis on Cloud

    Local CSV + CLoud Storage -> Spark Processing -> Output -> Dashboard

Go to aws.amazon.com
Login to AWS Console

Select Region
    Top right corner -> Select: us-east-1
    Use SAME region everywhere


Dataset:
    sales.csv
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

Step 3: Create S3 Bucket
    AWS Console  -> Search S3
    Click Create bucket

    Fill:
        Bucket name -> bigdata-demo-yourname
        Region -> us-east-1

    Leave everything default
        Click Create bucket

Step 4: Upload File to S3
    Open your bucket
    Click Upload
    Click Add files -> select sales.csv
    Click upload

    Done: File is now in cloud.

Step 5: Create Key Pair
    Go to EC2
    Left side -> Key Pairs
    Click -> Create key pair

    Fill:
        Name -> emr-key
        Type -> RSA
        FOrmat -> .pem
    
    Click Create

    File will download -> Keep it SAFE


Step 6: Create IAM Roles (Very Important)
    Go to EMR service
    Click Create EMR roles automatically

    You will see option:
        Create EMR roles automatically.
    
    Click it.

    This creates:
        EMR_DefaultRole
        EMR_EC2_DefaultRole

Step 7: Create EMR Cluster (Quick)
    Go to EMR -> Create cluster -> Quick cluster

    Fill:
        Cluster name -> bigdata-project-cluster
        Release - latest
        Applications - Hadoop + Spark (Default)
        IAM roles -> Default (auto-created)
    
    Click Create cluster.

    You should wait 5 or 10 minutes.

    Check Status:
        Go to cluster -> Status should be:
            Waiting (Green)
        
        Now you will see:
            Primary node public DNS

Step 8: Connect to Cluster (SSH)
    On your laptop:
    Open  (Git Bash) on Windows

    Make sure: Copy .pem file to C:\emr

    Go to folder where .pem file is:
        cd c:\emr

        chmod 400 emr-key.pem

    Connect:
        ssh -i "emr-key.pem" hadoop@<Master_public_DNS>

    You are inside EMR machine

Step 9: Start Spark
    pyspark


Step 10: Read Data from S3  
    from pyspark.sql import SparkSession
    spark = SparkSession.builder.appName("FinalProject").getOrCreate()
    df = spark.read.csv("s3://bigdata-demo-<yourname>/sales.csv", header=True,inferSchema=True)
    df.show()

Step 11: Process Data
    Product-wise Sales
        df.groupBy("Product").sum("Sales").show()

    Region-wise Sales
        df.groupBy("Region").sum("Sales").show()

Step 12: Save Results to S3
    df.groupBy("Product").sum("Sales") \
        .write.csv("s3://bigdata-demo-<yourname>/output/product/"",header=True)

    df.groupBy("Region").sum("Sales") \
        .write.csv("s3://bigdata-demo-<yourname>/output/region/",header=True)

Step 13: Check Output  
    Go to S3 bucket
    Open:
        output/product
        output/region

    you will see CSV files

Step 14: Download Output
    Click file inside S3
    Click Download


Step 15: Visualize
    Open i:
        Excel or
        PowerBI

    Bar Chart -> Product vs Sales
    Pie Chart -> Region

Step 16: Stop Cluster   
    Go to EMR -> Clusters
    Select cluster
    Click terminate

    Avoice charges.

Final Result
    You have successfully done:
        Upload data to cloud
        Process using Spark
        Store results in S3
        Download & Visualize

Interview:
    I built an end-to-end big data pipeline using AWS S3 EMR (Spark), and
    visualization tools.


1. What is the primary purpose of this Netflix project?

A. Gaming
B. Data analysis
C. Web development
D. Networking

2. Which AWS service is used to store dataset?

A. EC2
B. S3
C. Lambda
D. RDS

3. What is Amazon S3?

A. Database
B. Storage service
C. Compute engine
D. Visualization tool

4. Which service is used to run Spark jobs?

A. S3
B. EMR
C. IAM
D. CloudWatch

5. What is Apache Spark mainly used for?

A. Storage
B. Networking
C. Data processing
D. Security

6. Which command is used to start Spark in EMR?

A. start-spark
B. spark-run
C. pyspark
D. run-spark

7. Which format is used for dataset in this project?

A. JSON
B. XML
C. CSV
D. TXT

8. Which column represents type of content?

A. genre
B. type
C. country
D. show_id

9. What does groupBy() do in Spark?

A. Filters data
B. Groups data
C. Deletes data
D. Sorts data

10. Which function is used to count records?

A. total()
B. count()
C. sum()
D. size()

11. Which query finds most popular genre?

A. filter()
B. groupBy() + count()
C. show()
D. read()

12. Which operation is used to sort data?

A. filter()
B. orderBy()
C. groupBy()
D. map()

13. Where are processed results stored?

A. EC2
B. S3
C. IAM
D. Redshift

14. What is IAM used for?

A. Data processing
B. Security & access control
C. Storage
D. Visualization

15. What is a key pair used for?

A. Data storage
B. Login to cluster
C. Data processing
D. Visualization

16. Which tool is used for dashboard creation?

A. Spark
B. Hadoop
C. Microsoft Power BI
D. EC2

17. What does df.show() do?

A. Saves data
B. Displays data
C. Deletes data
D. Filters data

18. What is the purpose of release_year column?

A. Genre
B. Content type
C. Year of release
D. Region

19. What should you do after completing EMR work?

A. Restart cluster
B. Terminate cluster
C. Ignore it
D. Upgrade it

20. Why is cloud used in this project?

A. For gaming
B. For scalability
C. For design
D. For UI