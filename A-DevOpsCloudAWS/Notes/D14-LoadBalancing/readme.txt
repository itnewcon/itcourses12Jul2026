Load Balancing and Auto Scaling

Today we learn one of the most important production concepts in DevOps:
    Load Balancing
    High Availability
    Auto Scaling
    Fault Tolerance

This architecture is used by:
    Netflix
    Amazon
    Flipkar
    Paytm
    Banking Applications

    Almost every real-world production system uses:
        Users -> Load Balancer -> Multiple Servers


Learning Objectives
    Understand Load Balancer Concept
    Learn Application Load Balancer
    Understand Auto Scaling
    Launch multiple EC2 instances
    Configure Apache Web Server
    Create Target Group
    Create Application Load Balancer
    Deploy multiple EC2 instances
    Distribute traffic across servers

What is a Loader Balancer ?
    A load balancer distributes incoming traffic across multiple servers
    Instead of sending all users to one server, it distributes them.

if only one server handles all requests:
    server will crash
    websites becomes slow

    To solve this, we use Load Balancer

    It distributes traffic across multiple servers.

    User Requests
        ↓
    Load Balancer
        ↓
    Server 1
    Server 2
    Server 3

    Each server handles some users.    

    Imagine:
        10,000 users open your website.
        But you only have ONE server

    What happens?
        CPU becomes high
        RAM becomes full
        Website becomes slow
        Server crashes

    This is called:
        Single Point of Failure
        Meaning:
            If one server dies → entire application dies.


        Amazon Sale starts.
            Millions of users open website.

            If only one server exists:
            Website crash

        To solve this:
            We use:
                Load Balancer

What is Load Balancer?
    A Load Balancer distributes traffic across multiple servers.
        Instead of:
            All users → One server

        We do:
            Users
            ↓
            Load Balancer
            ↓
            Server 1
            Server 2
            Server 3

        Now:
            Traffic is shared
            No overload
            Faster response
            High availability   


Think of supermarket billing counters.

    Without load balancer:
        100 customers → One counter

        Huge queue.

    With load balancer:
        100 customers
            ↓
        Counter 1
        Counter 2
        Counter 3

        Faster processing.

        Load Balancer works SAME WAY.

Types of AWS Load Balancers
    Application Load Balancer  -  works on - HTTP/ HTTPS
    Network Load Balancer   - TCP/ UDP
    Gateway Load Balancer   - Security appliances


Today we focus on Application Load Balancer (ALB)

What is Application Load Balancer ?
    ALB works at layer 7 (HTTP/HTTPS)
    Meaning:
        it understands:
            URLs
            HTTP
            HTTPS
            Hostnames
            Headers

    Example of ALB Routing
        Suppose:
            example.com/api

        Go to:
            API Servers

        But:
            example.com/images

        Go to:
            Image Servers

        This is called: Path-Based Routing

    



    it can route traffic based on:
        URL path
        Hostname
        HTTP headers

    Example:
        example.com/api -> server A
        example.com/images -> server B
    

    Users
        ↓
    Application Load Balancer
            ↓
    -------------------------
    ↓           ↓          ↓
    Server 1   Server 2   Server 3


What is Auto Scaling ?
    Traffic is NOT always same.
    Example:
        Morning:
            100 users

        Night Sale:
            100,000 users

        Auto scaling automatically adds or removes servers based on traffic



    Normal traffic -> 2 servers
    High traffic -> 6 servers
    Low traffic -> 2 servers

Benefits:
    High availability
    Cost optimization
    Automatic scaling

DevOps Architecture
    Users -> Load Balancer -> Auto Scaling Group -> Multiple EC2 instances
    This is a standard production Architecture.



Hands-On Practical
Now we build everything practically

Launch Two EC2 Instances

P1 - Launch Two EC2 instances
    Step 1 - AWS Console -> EC2 -> Go to EC2 Dashboard
        
        
    Step 2 - launch First EC2 instance
        Click: Launch Instance
            Name: web-server-1
            Use: Amazon Linux
            Instance type: t3.micro
            Key Pair:devops-key.pem
            Network Settings
                Click:  Edit
                Allow:
                    Type	Port
                    SSH	    22
                    HTTP	80

                Source:  0.0.0.0/0

        Create two servers
            Repeat all same steps for web-server-2

        Names: web-server-1, web-server-2

        Allow inbound rule:
            HTTP (Port 80)
            HTTPS (Port 443)

        Final result:
            Now you should have:
                web-server-1
                web-server-2

                Both running

        

P2 - Install Apache Web Server
    Connect to EC2 using SSH
    Open Gitbash/ Terminal
    > chmod +x 400 devops-key
    > ssh -i devops-key.pem ec2-user@PUBLIC-IP

    Install Apache Web Server
        it serves web pages to users

    install apache    
    > sudo yum update -y
    > sudo yum install httpd -y

    Start Apche:
        sudo systemctl start httpd
        sudo systemctl enable httpd


    Repeat on Server 2 : web-server-2

P3 - Create Different Web Pages
    We want to identify which server responds
    On Server 1:
        sudo nano /var/www/html/index.html

        <h1>Server 1</h1>

    On Server 2:
        > sudo nano /var/www/html/index.html

        Type:    <h1>Server 2</h1>

        CTRL + O
        ENTER
        CTRL + X

        > 
    Now each server shows different page.


    Test Directly
        Open browser:
            http://EC2-PUBLIC-IP

        Server 1 shows:
            Server 1

        Server 2 shows:
            Server 2

P4 -  Create Target Group
    EC2 -> Target Groups
    Click: Create target group

    Target Type -> instances
    Protocol -> HTTP
    Port -> 80

    Name:
        devops-target-group
        Register both EC2 instances
    Click create target group

P5 - Create Application Load Balancer
    Step 1 - EC2 -> Load Balancer
    Click: Create Load Balancer
    Choose: Application Load Balancer
    Configuration
        Name:  devops-alb
        Scheme: Internet-facing
        Listener:  HTTP-Port 80
        Select VPC and public subnets
            Select 2 public subnets
            use-east-1a
            use-east-1b
        
        why?
            for high availability

        Security Group:
            Allow:
                HTTP - 80



    Attach Target Group
        choose: devops-target-group
        Click: Create Load Balancer

        Wait: AWS needs 3 minutes
        State becomes: Active

P6 - Test Load Balancer        
    Copy DNS Name
        http://devops-alb-123.us-east-1.elb.Amazonaws.com

    open in browser -> Paset URL
    Refresh multiple times.
        Server 1
        Server 2
        Server 2
        Server 1           

    SUCCESS - Traffic is distributed


    What happened internally ?
        User Request
            ↓
        Load Balancer
            ↓
        Chooses healthy server
            ↓
        Returns response

    Each refresh may hit different server.



PART 10 — Auto Scaling Concept
    Current Problem
        Right now:
            We manually created 2 servers.
            But production systems need automatic scaling.

    Auto Scaling Group (ASG)
        ASG automatically:
            Launches instances
            Terminates instances
            Maintains desired count
        Example Configuration
            Setting	        Value
            Minimum	        2
            Desired	        2
            Maximum	        6


        Meaning:

            Never below 2
            Start with 2
            Can grow till 6

    Auto Scaling Trigger:
        if CPU reaches > 70%
        Then: Launch new EC2

        If CPU < 20%
            Then: Terminate EC2

    Real Production Flow
        Heavy Traffic
            ↓
        CPU High
            ↓
        Auto Scaling launches new server
            ↓
        Load Balancer starts using it

        Fully automatic.






















        
  *****
        if test load balaner not working

        Step 1 — Check Load Balancer Status

Go to:

EC2 → Load Balancers

Look at the State column.

It should show:

Active

If it shows:

Provisioning

Wait 2–3 minutes.

AWS needs time to create the load balancer.

Step 2 — Check Target Group Health

Go to:

EC2 → Target Groups → devops-target-group

Click:

Targets

Look at Health Status.

Good result:

Healthy
Healthy

Bad result:

Unhealthy

If it shows Unhealthy, the load balancer cannot send traffic.

Common reason: Apache not running.

Check on EC2:

sudo systemctl status httpd

If not running:

sudo systemctl start httpd
Step 3 — Check Security Group (Very Common Issue)

Go to:

EC2 → Load Balancers → devops-alb

Click:

Security Groups

Inbound rules must allow:

Type	Port	Source
HTTP	80	0.0.0.0/0

If missing → Add rule.

Step 4 — Check EC2 Security Group

Now check your EC2 instances.

Go to:

EC2 → Instances → web-server-1

Open Security Group.

Inbound rules must allow:

Type	Port
HTTP	80

If HTTP is blocked → Load Balancer cannot reach server.

Step 5 — Check Target Group Port

Go to:

Target Groups → devops-target-group

Check:

Protocol : HTTP
Port : 80

If port is wrong → requests fail.

Step 6 — Test Apache Directly

Open EC2 public IP in browser.

Example:

http://EC2-PUBLIC-IP

If page does NOT open:

Apache is not installed correctly.

Install again:

sudo yum install httpd -y
sudo systemctl start httpd
Step 7 — Use Correct URL

Do NOT use EC2 IP.

Use Load Balancer DNS name.

Example:

http://devops-alb-123456.us-east-1.elb.amazonaws.com

You get this in:

EC2 → Load Balancers → DNS Name
Step 8 — Check Subnets (Another Common Problem)

When creating AWS Application Load Balancer, you must select 2 public subnets.

If wrong subnets selected → load balancer not reachable.

Most Common Beginner Problem

90% of the time it is:

  Target group Unhealthy

because Apache is not running.

Quick Test Command

SSH into server and run:

curl localhost

You should see:

<h1>Server 1</h1>

If this works → server is correct.





  ******















Testing:
Step 8 – Create Target Group

Go to:

EC2 → Target Groups

Click:

Create target group

Settings:

Target type

Instances

Protocol

HTTP

Port

80

Name:

devops-target-group

Click Next.

Select:

web-server-1
web-server-2

Click:

Include as pending below

Then:

Create Target Group
Step 9 – Create Load Balancer

Go to:

EC2 → Load Balancers

Click:

Create Load Balancer

Choose:

Application Load Balancer

This is AWS Application Load Balancer.

Configuration

Name:

devops-alb

Scheme:

Internet-facing

Listener:

HTTP : 80

Select 2 public subnets.

Security Group

Allow:

HTTP (80)
Target Group

Select:

devops-target-group

Click:

Create Load Balancer

Wait 1–2 minutes.

Step 10 – Test Load Balancer

Open Load Balancer.

Copy DNS Name.

Example:

http://devops-alb-123456.us-east-1.elb.amazonaws.com

Paste in browser.

Refresh multiple times.

You will see:

Server 1
Server 2
Server 1
Server 2

This means traffic is distributed.         