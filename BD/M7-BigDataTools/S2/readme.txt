Day 2 - AWS Fundamentals

Yesterday we learned cloud basics. 
Today we will work with the world's most popular cloud platform - AWS

Learning Objectives
    By the end of this session, you will:
        Understand AWS basics
        Learn core AWS services
        Create AWS account
        Upload file to cloud storage (S3)


Part 1 - What is AWS ?
    AWS is a cloud platform by Amazon
    Provides:
        Storage 
        Servers
        Databases
        AI services

    Companies using AWS:
        Netflix
        Amazon
        Startups
    
    "AWS" = Renting servers and storage from Amazon

Part 2 - AWS Global Infrastructure
    Geographic locations
        US East
        Europe

    Availability Zones
        Data centers inside a region

        High Availability
        Fault tolerance

    Why multiple Servers in multiple servers?
        To avoid failure, if one goes down
    

Part 3 - Core AWS Services
    Amazon S3
        Used for:
            Stroing files
            Images
            Big data

        Key Concepts:
            Bucket = folder
            Object = file

    Amazon EC2
        Virtual Server in Cloud
        
        Used for:
            Running applications
            Hosting websites

    
Part 4 - Create AWS Account
    Go to AWS website
    Click Create Account
    Enter:
        Email
        Password

        Phone Number
        Payment method
    
    AWS Free Tier available
    Avoid paid services


    

Part 5 - S3 Hands-on
    Task: Upload File to S3
        Step 1: Login to AWS
            Open AWS Console
        
        Step 2: Search S3
            S3 in search bar

        Step 3: Create Bucket
            Click: Create bucket
            Fill:
                Bucket name: Unique
                Region: (default)
                Click: Create
            
        Step 4: Upload File
            Open bucket
            Click Upload
            Select file
            Click Upload

        Step 5: View File
            File is now stored in cloud

        Bucket -> container
        File -> object
        


    [ If you create default options, public access is blocked ]
    [ so how to enable access to the uploaded file ? ]

        1. Go to AWS Console
        2. Open S3
        3. Open your bucket
        5. Go to permission tab
        6. Click Edit [ Block public access (bucket settings) Edit]
        7. uncheck block access [ Block public access (bucket settings) ]
            Save Changes
        8. Bucket policy - Edit
            {
                "Version": "2012-10-17",
                "Statement": [
                    {
                        "Sid": "PublicRead",
                        "Effect": "Allow",
                        "Principal": "*",
                        "Action": "s3:GetObject",
                        "Resource": "arn:aws:s3:::amzn-vishal-abc/*"
                    }
                ]
            }

            Save Changes

            Explain ?
                "Principal": "*" → Anyone
                "Action": "s3:GetObject" → Read access
                "Resource" → All files in bucket
        

            Select Object from Bucket [ like selecting file from folder ]
            and copy object url to browser new page and enter
            it should open image in a new tab.


            https://amzn-vishal-abc.s3.ap-south-2.amazonaws.com/poo-home.jpg

        
            AccessDenied occurs because S3 objects are private by default; 
            we need to configure public access or permissions.


Part 6 - EC2
    Launch Instance
    Choose OS
    Select Instance type
    Connect via SSH


Part 7 - Discussion
    What is AWS
        Cloud Platform

    What is S3 ?
        Storage service

    What is EC2 ?
        Virtual Server

    Today we learned how to store data in cloud using AWS S3,
    Which is used in real-world big data systems.


Part 8 - Assignment
    Create S3 bucket
    Upload 2 files
    Share bucket name








