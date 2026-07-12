Launch EC2 Instance

Learning Goals:
    Understand what EC2 is
    Launch a virtual server
    Connect using SSH
    Install software on server
    Stop and terminate instance safely

What is EC2?

EC2 = Elastic Compute Cloud
    It is a virtual server provided by
        Amazon Web Services

    Instead of buying physical server
    you launch server in cloud in minutes


In real companies:
    Developers push code
    DevOps deploys app on EC2
    Users access website from EC2 server

STEP 1 – Login to AWS Console
    Go to AWS website
    Click Sign In - root user
    Open Management Console

STEP 2 – Select Region

    Top-right corner → Select region

    Example:
        Asia Pacific (Mumbai)
        US East (N. Virginia)

STEP 3 – Open EC2 Dashboard
    Click Services
    Search → EC2
    Click EC2
    You are now inside EC2 dashboard.

STEP 4 – Launch Instance
    click: launch instance
    name: DevOps-Server (Free Tier eligible)
    select: Amazon Linux 2 or Ubuntu (Free Tier eligible)
    choose: t3.micro (FTE)

    Always choose Free Tier to avoid charges.
    Create Key Pair: devops-key 
    select: RSA, .pem format
    click: create key pair

    Never share this file.

    Network Settings: SSH 22 allow, HTTP 80 allow

    storage: 8GB (Free Tier)
    Click Launch Instance

    RUNNING

STEP 5 – Connect to EC2 (Windows Machine)
    Option 1 – Using Git Bash (Recommended)
     Move your downloaded .pem file to:
        C:\Users\YourName\
    Open Git Bash.

    Give Permission to Key
        chmod 400 devops-key.pem


    Connect via SSH

    Copy Public IP from EC2 dashboard.

    Then:

    ssh -i devops-key.pem ec2-user@YOUR_PUBLIC_IP        
    
    ec2-user@51.20.98.2


Case 1 UBUNTU OS - ssh -i devops-key.pem ubuntu@YOUR_PUBLIC_IP        

Step 1 — Update Packages
    > sudo apt update
Step 2 — Install Apache
    > sudo apt install apache2 -y
Step 3 — Start Apache
    > sudo systemctl start apache2
Step 4 — Enable Apache on Boot
    > sudo systemctl enable apache2
Step 5 — Check Status (Optional)
    > sudo systemctl status apache2

You should see something like:
    active (running)

Press q to exit.
    
STEP 7 – Test Web Server
    Open browser.
    Paste:
        http://YOUR_PUBLIC_IP










Case 2 — Amazon Linux (Most Common on EC2)

Use yum or dnf.

Update packages
> sudo yum update -y

Install Apache - 80
> sudo yum install httpd -y

Start Apache
> sudo systemctl start httpd

Enable Apache at boot
> sudo systemctl enable httpd

Check status
> sudo systemctl status httpd

Press q to exit.

Step 3 — Test Web Server

Open browser and paste:

http://YOUR_PUBLIC_IP

You should see Apache Test Page.




    Step 4 — If Page Not Opening

    Check Security Group in **Amazon Web Services:

    Allow HTTP port 80

    Type: HTTP
    Port: 80
    Source: 0.0.0.0/0
    Visual Flow
    SSH → EC2
        ↓
    Check OS
        ↓
    Ubuntu → apt
    Amazon Linux → yum
        ↓
    Install Apache
        ↓
    Start Service
        ↓
    Open Public IP

    STEP 7 – Test Web Server
        Open browser.
        Paste:
            http://YOUR_PUBLIC_IP


