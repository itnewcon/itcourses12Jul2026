Serverless Data Engineering

Introduction to serverless computing
AWS lambda
Azure functions
Google Cloud Functions
Hands-on: Build a Serverless ETL Pipeline (AWS)

Learning Goal:
    What serverless computing is, why companies use it, and build their first Serverless ETL
    pipeline using AWS lambda

Definition:
    The cloud provider manages:
        Servers
        Operating System
        RAM
        CPU
        Scaling
        Availability
        Patching

    We don't manage servers.


    AWS, Azure, Google CP manages servers for us.


Traditional vs Serverless

Application -> Server -> OS -> Hardware 
[ you manage everything ]



Your code -> Cloud provider

Cloud manages infrastructure


Advantages
    No server management
    Automatic scaling
    Pay only when code runs
    Easy deployment
    High Availability

Disadvantages
    Execution time limits
    Vendor lock-in
    Limited runtime duration






Serverless Platforms

AWS Lambda

    Most popular.
    Runs Python, Java, Node.js, C#, Go, and more.
    Example:
        Upload a file.
        ↓
        Lambda runs.
        ↓
        Process file.

Azure Functions
    Microsoft's Serverless platform.
    Popular in .NET environments.
    Example:
        Upload invoice.
        ↓
        Azure Function extracts data.

Google Cloud Functions

    Google's Serverless service.
    Popular with Firebase and GCP.

    Comparison
    AWS	            Azure	                Google
    Lambda	        Azure Functions	        Cloud Functions
    Most Popular	Best with Microsoft	    Best with GCP


use cases

Companies use Serverless for:
    ETL Pipelines
    Image Processing
    Log Processing
    Email Notifications
    API Backends
    File Conversion
    AI Model Inference


    Customer Uploads PDF

    S3

    Lambda

    Extract Text

    Store in Database 









AWS Account Setup
    Free Tier

    Login: Search for Lambda

Create your first lambda function.




Create Your First Lambda Function

    Click: Create Function

    Choose: Author from Scratch

    Function Name: hello-lambda

    Runtime : Python 3.12

    Click: Create Function

    You'll see:
        def lambda_handler(event, context):
            return {
                'statusCode':200,
                'body':'Hello Lambda'
            }

    Click
        Deploy

    Click
        Test

    Create Test Event
    {}

    Run
        Output
        Hello Lambda

    You created your first Serverless application.




Hands-on ETL Pipeline
    E - Extract
    T - Transform
    L - Load

Business Problem
Daily CSV arrives.

Need to:
    Extract
    ↓
    Transform
    ↓
    Store

Architecture
    CSV
    ↓
    S3
    ↓
    Lambda
    ↓
    Clean Data
    ↓
    Store Output

Step 1
    Create S3 Bucket
    Search : S3

    Create Bucket
    Example
        student-etl-demo

    Inside create folders
        raw/
        processed/

Step 2
    Upload
        orders.csv

    Example
        order_id,customer,amount
        1,Rahul,5000
        2,Priya,7000
        3,Amit,-500
        4,Neha,9000

    Notice: Negative amount.

    Need cleaning.

Step 3
    Lambda Code

    Install locally first:

    pip install pandas

    Example logic:
        import pandas as pd
        df = pd.read_csv("orders.csv")
        df = df[df["amount"] > 0]
        print(df)

    Transformation: Remove negative values.

    Expected Output
        1 Rahul 5000
        2 Priya 7000
        4 Neha 9000

Step 4

    Upload Lambda

    Use:

    Zip deployment package (for simple projects)
    Or layers / container images for larger dependencies like pandas

    AWS Lambda has package size limits, 
    so larger Python libraries often require Lambda Layers or container images.

Step 5
    Add Trigger

    Inside Lambda

    Add Trigger

    Choose
        S3
    Event
        Object Created

    Now
        Upload CSV
        ↓
        Lambda automatically executes
        ↓
        ETL runs



Interview Questions
Q1

What is Serverless Computing?

Running code without managing servers.

Q2

Who manages servers?

Cloud provider.

Q3

Most popular Serverless service on AWS?

AWS Lambda.

Q4

Can Lambda scale automatically?

Yes.

Q5

What event can trigger Lambda?

S3 Upload
API Gateway Request
CloudWatch Schedule
SNS Message
SQS Queue Message
Q6

Why companies use Serverless?

Lower cost
Automatic scaling
No server management
Q7

Difference between EC2 and Lambda?

EC2	Lambda
Manage server	No server management
Always running	Runs only when triggered
Pay for uptime	Pay per execution




Mini Hands-on Assignment

Create:
    AWS Free Tier Account
    One S3 Bucket
    One Lambda Function
    Upload a sample orders.csv
    Configure the S3 trigger
    Modify the Lambda function to:
    Remove rows where amount <= 0
    Count total valid orders
    Print "ETL Completed Successfully" in the logs
    Verify the Lambda execution in CloudWatch Logs.



    Today we learned:
        What is Serverless Computing
        Traditional vs Serverless Architecture
        AWS Lambda
        Azure Functions
        Google Cloud Functions
        S3 Event Triggers
        Building a Serverless ETL Pipeline
        Cost Benefits
        Real-World Use Cases
        Common Interview Questions


