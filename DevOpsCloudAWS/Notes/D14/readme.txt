Load Balancing and Auto Scaling

Learning Objectives
    Understand Load Balancer Concept
    Learn Application Load Balancer
    Understand Auto Scaling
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

What is Application Load Balancer ?
    ALB works at layer 7 (HTTP/HTTPS)

    it can route traffic based on:
        URL path
        Hostname
        HTTP headers

    Example:
        example.com/api -> server A
        example.com/images -> server B
    
What is Auto Scaling ?
    Auto scaling automatically adds or removes servers based on traffic

    Normal traffic -> 2 servers
    High traffic -> 6 servers
    Low traffic -> 2 servers

    High availability
    Cost optimization
    Automatic scaling

DevOps Architecture
    Users -> Load Balancer -> Auto Scaling Group -> Multiple EC2 instances

    This is a standard production Architecture.


P1 - Launch Two EC2 instances
    Go to EC2 Dashboard
    Click: Launch Instance
    Use: Amazon Linux
    Create two servers
    Names: web-server-1, web-server-2

    Allow inbound rule:
        HTTP (Port 80)

P2 - Install Apache Web Server
    Connect to EC2 using SSH

    ssh -i devops-key.pem ec2-user@PUBLIC-IP

    sudo yum update -y
    sudo yum install httpd -y

    Start Apche:
        sudo systemctl start httpd
        sudo systemctl enable httpd

P3 - Create Different Web Pages

    On Server 1:
        sudo nano /var/www/html/index.html

        <h1>Server 1</h1>

    On Server 2:
        sudo nano /var/www/html/index.html

        <h1>Server 2</h1>

    Now each server shows different page.

P4 -     Create Target Group
    EC2 -> Target Groups
    Click: Create target group

    Type -> instances
    Protocol -> HTTP
    Port -> 80

    Name:
        devops-target-group
        Register both EC2 instances
    Click create

P5 - Create Application Load Balancer
    EC2 -> Load Balancer
    Click: Create Load Balancer
    Choose: Application Load Balancer
    Configuration
        Name:
            devops-alb

            Scheme: Internet-facing
        Listener:
            HTTP-Port 80

        Select VPC and public subnets

    Attach Target Group
        devops-target-group

P6 - Test Load Balancer        
    Copy DNS Name
        http://devops-alb-123.us-east-1.elb.Amazonaws.com

    open browser

        Server 1
        Server 2
        Server 2
        Server 1           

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