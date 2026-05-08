AWS Mini project

EC2 + S3 + Load Balancer Setup

Launch Multiple EC2 servers
Host website on EC2
Use S3 for static content
Configure Load Balancer
Access Application via single URL


Today we are building a real-world architecture used by companies

Instead of one server:
    we will use Multiple servers
    Distribute traffic using Load Balancer
    Store static files in S3


This imporves:
    Performance
    Scalability
    Availability

Final architecture

    User -> LB -> EC2 WS1 , EC2 WS2 -> S3 static files

STEP 1 – Launch 2 EC2 Instances
Step 2 - INstall Apache Web Server on Both 
Step 3 - Create Different Web Pages
Step 4 - Create S3 Bucket
Step 5 - Create Target Group
Step 6 - Create Load Balancer
Step 7 - Test Project