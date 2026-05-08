AWC VPC (Virtual Private Cloud)

Learning Objectives
    By the end of this session, you will:

    Understand Virtual Private Cloud (VPC)
    Learn Subnet, Internet Gateway, Route Tables
    Create a custom VPC
    Create a public subnet
    Launch EC2 instance inside VPC

What is VPC ?
    VPC stands for Virtual Private Cloud

    It is a private network inside AWS Cloud where you launch your resources

    Example:
        EC2 instances
        Databases
        Load balancers
    
    Think of VPC like a private data center network in the cloud.

    Just like in an office network where you control:
        IP addresses
        subnets
        Internet access

    Similarly AWS allows us to control networking using VPC


VPC Components
    subnets
    internet Gateway
    Route tables

    Subnets
        A subnet is a smaller network inside a VPC

    VPC network
        10.0.0.0/16

    Subnets:
        10.0.1.0/24
        10.0.2.0/24
    
    Types of Subnets:
        Public Subnet   Internet accessible
        Private Subnet  No direct internet access


Internet Gateway (IGW)
    it allows resources inside VPC to connect to the internet
    without IGW:
        EC2 can not access internet

    Example:
        User -> Internet -> IGW -> VPC -> EC2


Route Tables
    Route Tables define how network traffic flows

    Example:
        Destination: 0.0.0.0/0
        Target: Internet Gateway
    Meaning:
        All internet traffic goes through IGW


Architecture
    Simple AWS Architecture:
        User -> internet -> IGW -> Public Subnet -> EC2

This is the basic cloud networking setup.    

    

Now we will create:
    Custom VPC
    Public subnet
    Internet gateway
    Launch EC2 instance


P1 - Create Custom VPC
    1. Open VPC Dashboard
        Login to AWS Console
        Search : VPC

    2. Create VPC
        Create VPC -> VPC only
        Enter: Name
            devops-vpc

    3. IPv4 CIDR block
        10.0.0.0/16

        Create VPC

P2 - Create Public Subnet
    Subnets -> Create subnet
    Select VPC:
        devops-vpc

    Subnet name:
        public-subnet

    CIDR block
        10.0.1.0/24    
    Click Create Subnet

P3 - Create IGW
    Internet Gateway -> Create
        devops-igw
    
    Click Create IGW

    Attach IGW to VPC
        Select IGW -> Actions -> Attach to VPC
        Choose:
            devops-vpc
        Now vpc has internet access.

P4 - Configure Route Table
    Route Tables
    Find route table of your VPC
    Edit routes
    Add route:  Destination
        0.0.0.0/0
    Target  
        Internet Gateway
    
    Save Route
        Now internet traffic will go through IGW
    
P5 - Associate Route Table with Subnet
    Subnet assications
    Add: public-subnet

    Now this subnet becomes public subnet

P6 - Launch EC2 in public subnet
    Go to EC2 dashboard
    Click:
        Launch instance
    Choose:
        Amazon Linux
    
    Network:
        devops-vpc
    
    Subnet:
        public-subnet

    Enable:
        Auto assign public IP -> Enable

    Launch instance

P7 - Connect to EC2
    Use SSH:
        ssh -i devops-key.pem ec2-user@PUBLIC-IP

    If connected successfully, your VPC networking is working.













