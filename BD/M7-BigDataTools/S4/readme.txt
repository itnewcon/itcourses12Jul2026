Day 4 - GCP - Google Cloud Platform

Till now we worked on AWS services like EC2, S3, and EMR
Today, we move to another major cloud platform.
    Google Cloud Platform

What is GCP ?
    GCP is a cloud platform provided by Google that offers:
        Compute services
        Storage services
        Big data Analytics
        Machine learning tools

    
    GCP allows us to run applications and process big data without managing physical servers.

GCP Services Overview
    Compute
        Virtual machines (similar to EC2)
    
    Storage
        Object storage (similar to S3)
    
    Big Data
        BigQuery
        Dataflow
    
    AI/ML
        Pre-built ML APIs
    
    Comparison

    EC2         Compute Engine
    S3          Cloud Storage
    EMR         Dataflow
    Redshift    BigQuery

    Every cloud provider gives similar services but with different names.



Tool 1: BigQuery
    BigQuery is:
        A serverless data warehouse
        Used to run SQL queries on huge datasets

    No server management
    Fast SQL queries
    Handles TBs of data

    Company wants:
        Sales analysis on 10 TB data

        BigQuery runs SQL -> Gives results in seconds

Tool 2: Google Cloud DataFlow

    Dataflow is:
        A data processing service
        Used for batch + streaming data

    What it does:
        Data Transformation
        ETL pipelines
        Real-time processing

    Streaming data from app -> Dataflow processes -> stores in BigQuery


    Difference

    Type        DataWarehouse       Processing
    Use         SQL queries         Data pipelines
    mode        serverless          Streaming+batch



Using Google Cloud Platform
Tool    BigQuery

Goal:
    Create GCP account
    Open BigQuery
    Run your first SQL query

Step 1 : Create GCP account
    https://cloud.google.com

    Get Started for free

    Sign in using: Gmail account

    Add details:
        Name
        Country
        Card details

    Google gives free credits (300$)

    You won't be charged if you stay within limits.

Step 2 : Open Google Cloud Console
    https://console.cloud.google.com

Step 3 : Create Project
    Folder for your work

    Top bar -> Click project dropdown
    Click New Project
    Enter:
        Name: my-first-project
    
    Click Create

    Output:
        Project create successfully

Step 4 - Enable BigQuery
    In searchbar -> type BigQuery
    Click: BigQuery Studio

Step 5 - Open Query Editor
    Compose New Query

Step 6 - Run Your First Query
    SELECT "Hello GCP World" AS message;

    Click Run

    Output: Hello GCP World

    Congrats. your first query is successful.

Step 7 - Run Real Big Data Query

SELECT name, SUM(number) as total
FROM `bigquery-public-data.usa_names.usa_1910_2013`
WHERE state = 'TX'
GROUP BY name
ORDER BY total DESC
LIMIT 5;


SELECT state, COUNT(*) as count
FROM `bigquery-public-data.usa_names.usa_1910_2013`
GROUP BY state
ORDER BY count DESC
LIMIT 5;


SELECT name, SUM(number) as total
FROM `bigquery-public-data.usa_names.usa_1910_2013`
GROUP BY name
ORDER BY total DESC
LIMIT 10;


SELECT name, SUM(number) as total
FROM `bigquery-public-data.usa_names.usa_1910_2013`
WHERE state = 'CA'
GROUP BY name
ORDER BY total DESC
LIMIT 5;


Aggregation Practice
    SELECT state, COUNT(*) as total_records
    FROM `bigquery-public-data.usa_names.usa_1910_2013`
    GROUP BY state
    ORDER BY total_records DESC
    LIMIT 5;

Task: Top 5 names in any state


Task Analyze trend of names over years
SELECT year, SUM(number) as total
FROM `bigquery-public-data.usa_names.usa_1910_2013`
GROUP BY year
ORDER BY year;


What is BigQuery?
What does serverless mean?
What is a dataset?
Difference between WHERE and GROUP BY?
Why use LIMIT?



1. What is Google Cloud Platform?

A. Operating System
B. Cloud computing platform
C. Programming language
D. Database

2. Which company provides GCP?

A. Amazon
B. Microsoft
C. Google
D. IBM

3. Which GCP service is similar to AWS EC2?

A. Cloud Storage
B. BigQuery
C. Compute Engine
D. Dataflow

4. Which GCP service is used for object storage?

A. BigQuery
B. Dataflow
C. Cloud Storage
D. Pub/Sub

5. What is BigQuery used for?

A. Hosting websites
B. Running SQL queries on big data
C. File storage
D. Virtual machines

6. BigQuery is an example of:

A. IaaS
B. SaaS
C. Serverless data warehouse
D. Operating system

7. What does “serverless” mean in BigQuery?

A. No internet required
B. No servers exist
C. No need to manage servers
D. Only runs on local machine

8. Which GCP service is used for data processing pipelines?

A. BigQuery
B. Google Cloud Dataflow
C. Compute Engine
D. Cloud Storage

9. Dataflow supports:

A. Only batch processing
B. Only streaming
C. Both batch and streaming
D. Neither

10. Which language is primarily used in BigQuery?

A. Java
B. Python
C. SQL
D. C++

11. What is a project in GCP?

A. A file
B. A folder/container for resources
C. A database
D. A server

12. Which dataset is commonly used for practice in BigQuery?

A. test-data
B. sample-data
C. bigquery-public-data
D. demo-db

13. What does LIMIT do in SQL?

A. Filters rows
B. Limits number of results
C. Groups data
D. Sorts data

14. Which clause is used to filter rows?

A. GROUP BY
B. ORDER BY
C. WHERE
D. LIMIT

15. Which clause is used for aggregation?

A. SELECT
B. GROUP BY
C. LIMIT
D. WHERE

16. What is the main advantage of BigQuery?

A. Manual server setup
B. Slow processing
C. Fast querying of large datasets
D. Only supports small data

17. Which GCP service is similar to AWS Redshift?

A. Dataflow
B. BigQuery
C. Cloud Storage
D. Compute Engine

18. What does Dataflow mainly handle?

A. UI design
B. Data processing
C. Image editing
D. Networking

19. What is required before using BigQuery?

A. Install software
B. Create GCP project
C. Install Java
D. Install Hadoop

20. What type of data can BigQuery handle?

A. Only structured
B. Only unstructured
C. Large structured datasets
D. Only images