AWS Storage

Learning Objectives
    Understand AWS storage services
    Learn difference between EBS and S3
    Attach EBS volume to EC2
    Create S3 bucket
    Upload files to S3

All these services are provided by
 Amazon Web Services.    

What is Cloud Storage?
    Cloud storage means storing files or data in remote servers 
    instead of local computers.

    Advantages:
        Scalable
        Secure
        Highly available
        Accessible from anywhere

    Cloud providers like Amazon Web Services offer different storage services.

    Two important ones are:
        • EBS
        • S3 

EBS – Elastic Block Store
    EBS is block storage used with EC2 servers.     

    Key features of EBS
        Used with EC2 instances
        Acts like a disk drive
        High Performance
        Data persists even if instance stops

    EC2 running database → store data in EBS


S3 – Simple Storage Service
    S3 is object storage.

    It stores files as objects inside containers called buckets.

    Examples of files stored in S3:
        • Images
        • Videos
        • Backup files
        • Website files
        • Logs

    Key Features of S3
        unlimited storage
        highly durable
        used for backups and static websites
        accessible via internet

Difference Between EBS and S3
Feature	        EBS	                S3
Type	        Block Storage	    Object Storage
Used with	    EC2 instances	    Internet storage
File access	    Mounted as disk	    Access via URL
Best for	    Databases	        Images, backups  





Practical 1 – Attach EBS Volume to EC2
Step 1 – Open EC2 Dashboard
    Login to AWS Console.
    Goto Services -> EC2
    Select Volumes from left menu

Step 2 – Create EBS Volume
    Click: Create Volume

    Configure:
        Size → 10 GB
        Type → gp2 (default)

    Select same Availability Zone as EC2 instance.
    Click Create Volume.

Step 3 – Attach Volume to EC2
    Select the volume.

    Click: Actions → Attach Volume

    Choose your EC2 instance.
    Device name example:
        /dev/xvdf

    Click Attach.

Step 4 – Connect to EC2 Server
    Open terminal:
        ssh -i deveops-key.pem ec2-user@16.112.57.148

Step 5 – Check Attached Disk
    Run command:
        lsblk

    You will see new disk like:
        xvdf    

Step 6 – Format the Disk

    Create filesystem:
        sudo mkfs -t ext4 /dev/xvdf

Step 7 – Create Mount Directory
    sudo mkdir /data            

Step 8 – Mount the Volume
    sudo mount /dev/xvdf /data

Check mounted disk:
    df -h

Now EBS is attached successfully. 



Upload File to S3
    Open S3 Dashboard
    Go to:   Servies -> S3 = Simple Storage Service

    Create Bucket
        Click : Create bucket 
        Enter name: devops-demo-bucket-123
        Note: Bucket names must be globally unique

    Choose Regions (same region)
    Create bucket

Upload file to S3
    Open your bucket
    click upload -> Add file index.html ...
    upload

    File is now stored in S3.


Make file public 
    Select uploaded file:
    Click:
        Actions -> Make public

        https://bucketname.s3.amazonaws.com/file

In real companies:

    • EC2 runs applications
    • EBS stores database files
    • S3 stores images, logs, backups

    Example architecture:
        User → Web App (EC2) → Database (EBS) → Images (S3)

Delete unused volumes
Delete unused S3 buckets
Monitor billing dashboard        

Today we learned:
    AWS storage services
    Difference between EBS and S3
    Attached EBS to EC2
    Mounted disk in Linux
    Created S3 bucket
    Uploaded files

Now you understand AWS storage fundamentals.