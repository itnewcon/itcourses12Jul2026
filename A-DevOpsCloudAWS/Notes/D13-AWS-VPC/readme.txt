AWS VPC (Virtual Private Cloud)

Learning Objectives
    By the end of this session, you will:

    Understand Virtual Private Cloud (VPC) [ office building - 65536 ip addresses]
    Learn Subnets,  [ office floors - 256 IP addresses ] 
    Internet Gateway [ access to public or specific ips], Route Tables [ access]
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
        Subnets
        Internet access
        Routing
        Security
        
    Similarly AWS allows us to control networking using VPC

    Office building -  VPC
    Different floors - Subnets
    Internet route - Internet Gateway
    Netwrok Rules   - Route Tables


VPC Components
    subnets
    internet Gateway
    Route tables

    Subnets
        A subnet is a smaller network inside a VPC
        Subnet is dividing big network into smaller manageable networks.

    Why do we need Subnets ?
        Organize resources
        Improve Security
        Separate public / private systems
        Control traffic
        Improve performance
        Create multi-tier architecture


    VPC network  - 65536  -  2 to the power 16
        10.0.   0.0/16

    Subnets:
        Public Subnet: 10.0.1.0/24  - 1.0 ? 1byte - 8 bits - 2tothe power 8=256 - 256 ip addresses
            from 256 5 IPS reserved internally
        
        10.0.2.0/24
        10.0.3.0/24

        10.0.1.0/24 ? network address/ number of fixed bits

    
    Types of Subnets:
        Public Subnet   Internet accessible
            Resources inside can:   
                Access internet
                be accessed from internet

            Web Servers
            Public EC2
                Public: Route table: 0.0.0.0/0 -> internet gateway
                                         1.0 -> 256 unique IPs

                Internet

                Internet Gateway

                Public Subnet

                EC2


        Private Subnet  No direct internet access
            mysql - 3306 port 

            Internet -> public subnet -> Application      ->   private subnet -> database
                                         www.example.com

            webserver  -  subnet public - nginx (mostly used on unix server)
            Application server - private
            database - private


        Availability zones and Subnets
            Each subnet exists inside one availability zone

           IT       -  public-subnet-1  -   ap-south-1a
           Finance  -   public-subnet-2 -   ap-south-1b


        Subnet components
            Route table - control traffic
            Internet Gateway - Intenet access
            Security group  - instance level firewall
            NACL    -   Subnet-level firewall


        Security group      Subnet
        firewall            Network division
        Applied to EC2      Applied to network


    AWS Reserved IPs in every subnet
        10.0.1./24
            Reserved: Network address, Router, DNS, Future use, Broadcast
            Usable IPs: 251


                vpc  10.0.0.0 / 16

                10.0.0.0 ?  Network.Network.Host.Host
                10.0.0.0 -> 10.0.000000000 000000000 - 2 to the power 16 - 65536


    public                                  private

    10.0.1.0/24                             10.0.2.0/24

    EC2 with Public IP                      Database Server

    Internet Gateway 0.0.0.0/0

    Internet







Internet Gateway (IGW)
    it allows resources inside VPC to connect to the internet
    without IGW:
        EC2 can not access internet
        SSH will fail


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

    




Understand What We are Building
    What is VPC ?
        A VPC is your private network inside AWS
            Office Bulding = VPC

            Inside Office:
                Floors = Subnets
            
    Our VPC Network
        10.0.0.0/16  -  65536          

    Our Public subnet
        Inside VPC:
            10.0.1.0/24  - smaller network - 256 IPs - AWS reserves 5 IPs - 251 IPs
            10.0.2.0/24

        Why public subnet ?
            EC2 needs: Internet access, sshs access

What We Will Build Today
    We will create:
        VPC
        10.0.0.0/16

        Inside VPC:

        Public Subnet
        10.0.1.0/24

        Attach:

        Internet Gateway

        Configure:

        Route Table

        Launch:

        EC2 Instance

        Final Architecture:

        Internet
            ↓
        Internet Gateway
            ↓
        Route Table
            ↓
        Public Subnet
            ↓
        EC2


Now we will create:
    Custom VPC
    Public subnet
    Internet gateway
    Launch EC2 instance

Login to AWS
    login using your AWS account

Open VPC Dashboard
    at top serch bar type: VPC

P1 - Create Custom VPC
    1. Open VPC Dashboard
        Login to AWS Console
        Search : VPC

    2. Create VPC
        Create VPC -> VPC only
        Enter: Name
            devops-vpc-nandkishore

    3. IPv4 CIDR block
        10.0.0.0/16

        Create VPC

P2 - Create Public Subnet
    Subnets -> Create subnet
    Select VPC:
        devops-vpc-nandkishore

    Subnet name:
        public-subnet-finance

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
    Open: Route Tables
    Find route table Associated with VPC
    Click: Edit routes
    Add route:  Destination
        0.0.0.0/0
    Target  
        Internet Gateway
        Select: devops-igw
    Save Route
        Now internet traffic will go through IGW
        Send all internet traffic through IGW

P5 - Associate Route Table with Subnet
    Route Table -> Subnet assications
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
    Get Public IP:
    Use SSH:
        ssh -i devops-key.pem ec2-user@PUBLIC-IP

    If connected successfully, your VPC networking is working.


This proves:
    VPC working
    Subnet working
    Route Table working
    Internet Gateway working
    Security Group working


                    Internet
                        |
                        |
                Internet Gateway
                        |
                        |
            ---------------------------------
            |          AWS VPC              |
            |       10.0.0.0/16            |
            |                              |
            |   Public Subnet              |
            |   10.0.1.0/24                |
            |                              |
            |      EC2 Instance            |
            |                              |
            ---------------------------------

Interview Questions
    What is VPC?
    A private network inside AWS where cloud resources are launched.

    What is a Subnet?
    A smaller network inside a VPC.

    Difference between Public and Private Subnet?
    Public subnet has route to Internet Gateway.
    Private subnet does not.

    What is Internet Gateway?
    A service that allows communication between VPC and internet.

    What is Route Table?
    A set of rules that determines where network traffic should go.

    How many IPs are available in 10.0.1.0/24?
    256 total IPs.
    AWS reserves 5.
    Usable = 251 IPs.

    Why use Private Subnets for Databases?
    For security. Databases should not be directly accessible from the internet.





