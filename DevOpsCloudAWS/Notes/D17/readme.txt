AWS S3 Static Website Hosting

Learning Objectives
    Understand static website hosting
    Create S3 bucket
    Upload website files
    Enable public access
    Configure permissions
    Access website via URL

Part 1 
    What is a Static Website ?
        A static website contains fixed content:
            HTML, CSS and JavaScript

        No backend code, no database

        Example:

            Portfolio website
            Landing page
            Company info site


    Why use S3 for Hosting ?
        Instead of EC2 server:
            No Server Management
            Very cheap
            Highly scalable
            Easy deployment
        
    Real Use Case - DevOps
        Developers build frontend -> upload to S3 -> Website live

    How S3 Website Hosting Works ?
        User -> Internet -> S3 bucket -> Static Files (HTML/CSS)
    
Part 2 - Hands-On Practical

P 1 - Create S3 Bucket
    Step 1 - Open S3
        Login to AWS Console
        Search: S3
    
    Step 2 - Create Bucket
        Click - Create Bucket

        Configuration
            Bucket Name: devops-static-website-123
            Region: Choose same region

        Public Access Settings
            Uncheck: Block all public access

            Tick confirmation checkbox
        
            Click: Create Bucket


P2 - Upload Website Files

    Step1 - Open bucket
        Click your bucket
    
    Step 2 - Upload Files
        Click: Upload -> Add Files
        Upload:
            index.html
            style.css
            image.png
        
        index.html
            <html>
            <head>
            <title>My Website</title>
            </head>
            <body>
                <h1> Hello from S3 Website</h1>
                <p> Deployed using AWS S3 </p>
            </body>
            </html>
        Click: Upload

P3 - Enable Static Website Hosting
    Go to Properties Tab
    Scroll To:
        Static website hosting

    Click: Edit
    Enable: Enable

    Set: Index Document
        index.html     

    Click: Save

    You will get a website endpoint URL
           http://devops-static-website-123.s3-website-us-east-1.amazonaws.com

    
P4 - Fix Permission
    If you open URL -> Access Denied

    Add Bucket Policy
        Permissions -> Bucket Policy

    Paste this Policy:
        {
            "Version": "2012-10-17",
            "Statement": [
                {
                "Sid": "PublicRead",
                "Effect": "Allow",
                "Principal": "*",
                "Action": "s3:GetObject",
                "Resource": "arn:aws:s3:::devops-static-website-123/*"
                }
            ]
        }
        Save
    
    Test Website
        Open browser
        Paste:
            S3 website URL

            Your website is live


    Real DevOps Architecture
        Frontend Hosting:
            S3 (Static Website)

        Backend:
            EC2 / API

        Advanced:
            S3 + CloudFront (CDN)

Practice Task
    Create S3 bucket
    Upload HTML file
    Enable website hosting
    Fix permissions
    Open website URL  

Tips:
    Bucket name must be unique
    Always configure permisssions correctly
    Do NOT store sensitive data in public bucket

Summary
    Today we learned:
        Static website concept
        S3 bucket
        File upload
        Public access configuration
        Hosting website on S3

When should we use S3 instead of EC2 ?
    Static websites
    Low cost hosting
    No server maintenance

Project: Host Portfolio Website on S3

