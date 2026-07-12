AWS S3 Static Website Hosting

You will be to take simple HTML website and make it live on the internet without
using any servers.

Learning Objectives
    Understand static website hosting
    Understand why organizations use S3 for hosting
    Create S3 bucket
    Upload website files
    Enable public access
    Configure bucket permissions
    Access website via public URL


Part 1 
    What is a Static Website ?
        A static website contains fixed content:
            HTML, CSS and JavaScript

        No backend code, no database

        Example:
            Portfolio website
            Landing page
            Company info site

        These pages often do not process data.
        They simply show content.
        This is called a Static Website.

    A static website contains fixed files that are delivered directly to users.

    Static website Characteristics
    Static Websites:
        Do not execute server-side code
        Do not connect to databases
        Are fast
        Are inexpensive to host
        Are easy to deploy
        

    Why use S3 for Hosting ?
    Tradionally, hosting requires servers.
        User -> web server -> website files
        You must manage:
            OS
            Patching
            Security Updates
            Storage
            Availability

        Problems with Tradional Hosting
            Suppose you host a small Portfolio website on a server
            You still have to manage:
                EC2 instances
                Security Groups - SG
                Linux updates
                Apache / Nginx
                Monitoring

            Too much work.

            It is like a single person is travelling in a plane.
            300 people.


        Amazon S3 stores files
        AWS serves them directly
        No server required

        Instead of EC2 server:
            No Server Management
            Very cheap - pay only for storage used
            Highly scalable - AWS automatically scales for 1 user or 1 million users
            Easy deployment - upload files, website becomes live

        Amazon S3 stores files
        AWS serves them directly
        No server required


        
    Real Use Case - DevOps
        Developers build frontend -> upload to S3 -> Website live

    How S3 Website Hosting Works ?
        User -> Internet -> S3 bucket -> Static Files (HTML/CSS)

        No Server
        No OS
        No Web server installation
    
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
            ACL Enabled for public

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
        ARN - COPY to Resource with /* at the end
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

